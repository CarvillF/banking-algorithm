#!/usr/bin/env python3
"""
Algoritmo del Banquero - Implementación en Python
CMP-4003 - Deber 4

Este programa determina si un sistema se encuentra en un estado seguro
dada una asignación actual de recursos y los posibles pedidos máximos
de cada proceso.

Parámetros de entrada:
1. Número de procesos
2. Número de tipos de recursos
3. Total de instancias de cada tipo de recurso en el sistema
4. Máximo de instancias de cada tipo de recurso que cada proceso podría necesitar (MATRIZ MAX)
5. Instancias de cada tipo de recurso ya asignadas a cada proceso (MATRIZ ALLOCATION)
"""

import sys
import json


def read_matrix(prompt, rows, cols):
    """Lee una matriz desde la entrada estándar."""
    print(prompt)
    matrix = []
    for i in range(rows):
        while True:
            try:
                row = input(f"  Proceso P{i} ({cols} valores separados por espacio): ")
                values = list(map(int, row.split()))
                if len(values) != cols:
                    print(f"  Error: Se esperan {cols} valores, se obtuvieron {len(values)}")
                    continue
                matrix.append(values)
                break
            except ValueError:
                print("  Error: Ingrese solo números enteros separados por espacios")
    return matrix


def read_vector(prompt, size):
    """Lee un vector desde la entrada estándar."""
    print(prompt)
    while True:
        try:
            values = list(map(int, input(f"  ({size} valores separados por espacio): ").split()))
            if len(values) != size:
                print(f"  Error: Se esperan {size} valores, se obtuvieron {len(values)}")
                continue
            return values
        except ValueError:
            print("  Error: Ingrese solo números enteros separados por espacios")


def calculate_need(max_matrix, allocation_matrix, num_processes, num_resources):
    """Calcula la matriz Need = Max - Allocation."""
    need = []
    for i in range(num_processes):
        row = []
        for j in range(num_resources):
            need_val = max_matrix[i][j] - allocation_matrix[i][j]
            if need_val < 0:
                print(f"\nError: El proceso P{i} tiene más recursos asignados que su máximo declarado para el recurso R{j}.")
                sys.exit(1)
            row.append(need_val)
        need.append(row)
    return need


def calculate_available(total, allocation_matrix, num_processes, num_resources):
    """Calcula el vector Available = Total - Sum(Allocation)."""
    available = list(total)
    for i in range(num_processes):
        for j in range(num_resources):
            available[j] -= allocation_matrix[i][j]
    
    for j in range(num_resources):
        if available[j] < 0:
            print(f"\nError: La suma de instancias asignadas del recurso R{j} ({sum(allocation_matrix[i][j] for i in range(num_processes))}) excede el total disponible ({total[j]}).")
            sys.exit(1)
    
    return available


def banker_algorithm(num_processes, num_resources, total, max_matrix, allocation_matrix):
    """
    Implementa el Algoritmo del Banquero.
    
    Retorna:
        tuple: (is_safe, safe_sequence)
            - is_safe: Boolean indicando si el estado es seguro
            - safe_sequence: Lista con el orden de ejecución segura (si aplica)
    """
    need = calculate_need(max_matrix, allocation_matrix, num_processes, num_resources)
    available = calculate_available(total, allocation_matrix, num_processes, num_resources)
    
    # Inicializar vectores
    work = list(available)
    finish = [False] * num_processes
    safe_sequence = []
    
    # Algoritmo de detección de estado seguro
    while len(safe_sequence) < num_processes:
        found = False
        for i in range(num_processes):
            if not finish[i]:
                # Verificar si Need[i] <= Work
                can_allocate = True
                for j in range(num_resources):
                    if need[i][j] > work[j]:
                        can_allocate = False
                        break
                
                if can_allocate:
                    # El proceso puede completarse
                    finish[i] = True
                    safe_sequence.append(i)
                    # Liberar recursos: Work = Work + Allocation[i]
                    for j in range(num_resources):
                        work[j] += allocation_matrix[i][j]
                    found = True
        
        if not found:
            # No se encontró ningún proceso que pudiera completarse
            return False, []
    
    return True, safe_sequence


def print_state(num_processes, num_resources, total, max_matrix, allocation_matrix, need, available):
    """Imprime el estado actual del sistema."""
    print("\n" + "=" * 60)
    print("ESTADO ACTUAL DEL SISTEMA")
    print("=" * 60)
    
    print(f"\nTotal de recursos: {total}")
    print(f"Available: {available}")
    
    print(f"\n{'Proceso':<10}", end="")
    for j in range(num_resources):
        print(f"{'Max':<6}", end="")
    for j in range(num_resources):
        print(f"{'Alloc':<7}", end="")
    for j in range(num_resources):
        print(f"{'Need':<6}", end="")
    print()
    
    for i in range(num_processes):
        print(f"P{i:<9}", end="")
        for j in range(num_resources):
            print(f"{max_matrix[i][j]:<6}", end="")
        for j in range(num_resources):
            print(f"{allocation_matrix[i][j]:<7}", end="")
        for j in range(num_resources):
            print(f"{need[i][j]:<6}", end="")
        print()


def interactive_mode():
    """Modo interactivo: solicita los datos por consola."""
    print("=" * 60)
    print("ALGORITMO DEL BANQUERO - Modo Interactivo")
    print("=" * 60)
    
    try:
        num_processes = int(input("\nNúmero de procesos: "))
        num_resources = int(input("Número de tipos de recursos: "))
        
        if num_processes <= 0 or num_resources <= 0:
            print("Error: El número de procesos y recursos debe ser mayor a 0.")
            sys.exit(1)
        
        total = read_vector("\nTotal de instancias de cada tipo de recurso:", num_resources)
        
        max_matrix = read_matrix(
            "\nMatriz MAX (máximo de recursos que cada proceso podría necesitar):",
            num_processes, num_resources
        )
        
        allocation_matrix = read_matrix(
            "\nMatriz ALLOCATION (recursos actualmente asignados a cada proceso):",
            num_processes, num_resources
        )
        
        need = calculate_need(max_matrix, allocation_matrix, num_processes, num_resources)
        available = calculate_available(total, allocation_matrix, num_processes, num_resources)
        
        print_state(num_processes, num_resources, total, max_matrix, allocation_matrix, need, available)
        
        is_safe, safe_sequence = banker_algorithm(
            num_processes, num_resources, total, max_matrix, allocation_matrix
        )
        
        print("\n" + "=" * 60)
        if is_safe:
            print("RESULTADO: El sistema está en un ESTADO SEGURO")
            sequence_str = " -> ".join([f"P{p}" for p in safe_sequence])
            print(f"Secuencia segura: {sequence_str}")
        else:
            print("RESULTADO: El sistema está en un ESTADO INSEGURO")
            print("No existe una secuencia segura de ejecución.")
        print("=" * 60)
        
    except (EOFError, KeyboardInterrupt):
        print("\n\nEntrada cancelada.")
        sys.exit(0)
    except ValueError as e:
        print(f"\nError de entrada: {e}")
        sys.exit(1)


def file_mode(filepath):
    """Lee los datos desde un archivo JSON."""
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        num_processes = data['num_processes']
        num_resources = data['num_resources']
        total = data['total']
        max_matrix = data['max']
        allocation_matrix = data['allocation']
        
        need = calculate_need(max_matrix, allocation_matrix, num_processes, num_resources)
        available = calculate_available(total, allocation_matrix, num_processes, num_resources)
        
        print_state(num_processes, num_resources, total, max_matrix, allocation_matrix, need, available)
        
        is_safe, safe_sequence = banker_algorithm(
            num_processes, num_resources, total, max_matrix, allocation_matrix
        )
        
        print("\n" + "=" * 60)
        if is_safe:
            print("RESULTADO: El sistema está en un ESTADO SEGURO")
            sequence_str = " -> ".join([f"P{p}" for p in safe_sequence])
            print(f"Secuencia segura: {sequence_str}")
        else:
            print("RESULTADO: El sistema está en un ESTADO INSEGURO")
            print("No existe una secuencia segura de ejecución.")
        print("=" * 60)
        
    except FileNotFoundError:
        print(f"Error: El archivo '{filepath}' no existe.")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: El archivo '{filepath}' no contiene JSON válido.")
        sys.exit(1)
    except KeyError as e:
        print(f"Error: Falta el campo requerido: {e}")
        sys.exit(1)


def main():
    """Función principal."""
    if len(sys.argv) > 1:
        if sys.argv[1] in ['-h', '--help']:
            print(__doc__)
            print("\nUso:")
            print("  Modo interactivo:  python banker.py")
            print("  Desde archivo:     python banker.py <archivo.json>")
            print("\nFormato del archivo JSON:")
            print("""
{
    "num_processes": 5,
    "num_resources": 3,
    "total": [10, 5, 7],
    "max": [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3]
    ],
    "allocation": [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2],
        [2, 1, 1],
        [0, 0, 2]
    ]
}
""")
            sys.exit(0)
        
        file_mode(sys.argv[1])
    else:
        interactive_mode()


if __name__ == "__main__":
    main()
