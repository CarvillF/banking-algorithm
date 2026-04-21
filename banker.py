import sys
import argparse


def parse_row(row_str, row_index, num_resources, matrix_name):
    """Analiza una cadena de números para una fila de la matriz."""
    try:
        values = [int(x) for x in row_str.split()]
        if len(values) != num_resources:
            print(f"Error: La fila '{row_index}' de {matrix_name} tiene {len(values)} valores, se esperaban {num_resources}.")
            sys.exit(1)
        return values
    except ValueError:
        print(f"Error: La fila '{row_index}' de {matrix_name} contiene valores no numéricos.")
        sys.exit(1)


def validate_dimensions(args):
    """Valida las dimensiones de las matrices basadas en -p y -r."""
    if len(args.maximo) != args.processes:
        print(f"Error: Se proporcionaron {len(args.maximo)} filas para --max, pero se especificaron {args.processes} procesos.")
        sys.exit(1)
    
    if len(args.alloc) != args.processes:
        print(f"Error: Se proporcionaron {len(args.alloc)} filas para --allocation, pero se especificaron {args.processes} procesos.")
        sys.exit(1)
    
    if len(parse_list(args.total, "--total")) != args.resources:
        print(f"Error: El vector --total tiene {len(parse_list(args.total, '--total'))} valores, se esperaban {args.resources}.")
        sys.exit(1)


def parse_list(arg, name):
    """Convierte un string de números separados por espacios en una lista de int (para --total)."""
    try:
        return [int(x) for x in arg.split()]
    except ValueError:
        print(f"Error: El argumento {name} debe contener solo números enteros.")
        sys.exit(1)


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
    Retorna (is_safe, safe_sequence)
    """
    need = calculate_need(max_matrix, allocation_matrix, num_processes, num_resources)
    available = calculate_available(total, allocation_matrix, num_processes, num_resources)
    
    work = list(available)
    finish = [False] * num_processes
    safe_sequence = []
    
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
                    finish[i] = True
                    safe_sequence.append(i)
                    for j in range(num_resources):
                        work[j] += allocation_matrix[i][j]
                    found = True
        
        if not found:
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
    for _ in range(num_resources):
        print(f"{'Max':<6}", end="")
    for _ in range(num_resources):
        print(f"{'Alloc':<7}", end="")
    for _ in range(num_resources):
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


def main():
    parser = argparse.ArgumentParser(
        description="Algoritmo del Banquero. Determina si un sistema se encuentra en estado seguro.",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog="""\
Ejemplo (5 procesos, 3 recursos):
  py banker.py -p 5 -r 3 \\
    --total "10 5 7" \\
    --max "7 5 3" "3 2 2" "9 0 2" "2 2 2" "4 3 3" \\
    --allocation "0 1 0" "2 0 0" "3 0 2" "2 1 1" "0 0 2"

Nota: Cada argumento para --max y --allocation representa un proceso (una fila).
"""
    )

    parser.add_argument('-p', '--processes', type=int, required=True,
                        help='Número de procesos.')
    parser.add_argument('-r', '--resources', type=int, required=True,
                        help='Número de tipos de recursos.')
    parser.add_argument('--total', type=str, required=True,
                        help='Vector de recursos totales. Ej: "10 5 7"')
    parser.add_argument('--max', type=str, required=True, nargs='+', dest='maximo',
                        help='Matriz Max. Cada argumento es una fila (un proceso). Ej: "7 5 3" "3 2 2"...')
    parser.add_argument('--allocation', type=str, required=True, nargs='+', dest='alloc',
                        help='Matriz Allocation. Cada argumento es una fila (un proceso). Ej: "0 1 0" "2 0 0"...')

    args = parser.parse_args()

    # Validar número de procesos vs filas
    validate_dimensions(args)

    # Parsear vectores y matrices
    total_list = parse_list(args.total, "--total")
    
    max_matrix = []
    for i, row in enumerate(args.maximo):
        max_matrix.append(parse_row(row, f"Proceso P{i}", args.resources, "--max"))

    alloc_matrix = []
    for i, row in enumerate(args.alloc):
        alloc_matrix.append(parse_row(row, f"Proceso P{i}", args.resources, "--allocation"))

    # Cálculos previos
    need = calculate_need(max_matrix, alloc_matrix, args.processes, args.resources)
    available = calculate_available(total_list, alloc_matrix, args.processes, args.resources)

    # Imprimir estado
    print_state(args.processes, args.resources, total_list, max_matrix, alloc_matrix, need, available)

    # Ejecutar algoritmo
    is_safe, safe_sequence = banker_algorithm(
        args.processes, args.resources, total_list, max_matrix, alloc_matrix
    )

    # Resultado
    print("\n" + "=" * 60)
    if is_safe:
        print("RESULTADO: El sistema está en un ESTADO SEGURO")
        sequence_str = " -> ".join([f"P{p}" for p in safe_sequence])
        print(f"Secuencia segura: {sequence_str}")
    else:
        print("RESULTADO: El sistema está en un ESTADO INSEGURO")
        print("No existe una secuencia segura de ejecución.")
    print("=" * 60)


if __name__ == "__main__":
    main()
