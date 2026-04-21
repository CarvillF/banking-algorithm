# Algoritmo del Banquero - Sistemas operativos Deber 4

## Miembros del Grupo

| Nombre | Contribución |
|--------|-------------|
| Carlos Flores | Implementación del algoritmo principal |
| Alex Luna | Diseño de la interfaz CLI y pruebas, configuración de Docker y documentación|

## Descripción

Implementación del **Algoritmo del Banquero** en Python. El programa determina si un sistema se encuentra en un **estado seguro** dada una asignación actual de recursos y los posibles pedidos máximos de cada proceso.

## Parámetros de Entrada (Línea de Comandos)

El programa utiliza argumentos de línea de comandos para facilitar la automatización y pruebas:

| Argumento | Descripción |
|-----------|-------------|
| `-p`, `--processes` | Número de procesos que compiten por recursos. |
| `-r`, `--resources` | Número de tipos de recursos en el sistema. |
| `--total` | Vector de recursos totales disponibles (ej: `"10 5 7"`). |
| `--max` | **Requerido una vez por proceso.** Indica los recursos máximos de ese proceso (ej: `"7 5 3"`). |
| `--allocation` | **Requerido una vez por proceso.** Indica los recursos asignados actualmente a ese proceso (ej: `"0 1 0"`). |

**Formato de matrices:** Las matrices se ingresan separando cada fila (proceso) con un argumento distinto entre comillas.
Ejemplo: `--max "7 5 3" "3 2 2"` significa que el Proceso 0 requiere `7, 5, 3` y el Proceso 1 requiere `3, 2, 2`.

## Parámetros de Salida

- **Estado del sistema**: SEGURO o INSEGURO.
- **Secuencia segura**: Orden de ejecución que garantiza finalización (si es seguro).
- **Matrices detalladas**: Visualización del estado actual (Allocation, Max, Need).

## Cómo Usar el Programa

### 1. Ejecución Directa (Con Python instalado)

Para el ejemplo clásico del enunciado (5 procesos, 3 recursos):

```bash
py banker.py -p 5 -r 3 \
  --total "10 5 7" \
  --max "7 5 3" "3 2 2" "9 0 2" "2 2 2" "4 3 3" \
  --allocation "0 1 0" "2 0 0" "3 0 2" "2 1 1" "0 0 2"
```

Para un ejemplo de estado inseguro:

```bash
py banker.py -p 3 -r 3 \
  --total "10 5 7" \
  --max "8 4 3" "6 2 2" "3 3 3" \
  --allocation "4 2 2" "3 1 2" "2 2 2"
```

### 2. Ejecución mediante Docker

```bash
## Ejemplo seguro
docker run cfloresvv/bankers-algorithm:latest python3 banker.py -p 5 -r 3 --total "10 5 7" \
  --max "7 5 3" "3 2 2" "9 0 2" "2 2 2" "4 3 3" \
  --allocation "0 1 0" "2 0 0" "3 0 2" "2 1 1" "0 0 2"

## Ejemplo Inseguro
docker run cfloresvv/bankers-algorithm:latest python3 banker.py -p 3 -r 3 --total "10 5 7" \
  --max "8 4 3" "6 2 2" "3 3 3" \
  --allocation "4 2 2" "3 1 2" "2 2 2"
```

Se incluyen también los comandos formateados listos para copiar y pegar:

```bash
## Ejemplo seguro
docker run cfloresvv/bankers-algorithm:latest python3 banker.py -p 5 -r 3 --total "10 5 7" --max "7 5 3" "3 2 2" "9 0 2" "2 2 2" "4 3 3" --allocation "0 1 0" "2 0 0" "3 0 2" "2 1 1" "0 0 2"

## Ejemplo inseguro
docker run cfloresvv/bankers-algorithm:latest python3 banker.py -p 3 -r 3 --total "10 5 7" --max "8 4 3" "6 2 2" "3 3 3" --allocation "4 2 2" "3 1 2" "2 2 2"
```

### 3. Ver ayuda

```bash
py banker.py --help
```

## Ejemplos de Uso

### Ejemplo 1: Estado Seguro

Al ejecutar el comando del ejemplo clásico, la salida será:

```
============================================================
ESTADO ACTUAL DEL SISTEMA
============================================================

Total de recursos: [10, 5, 7]
Available: [3, 3, 2]

Proceso   Max   Max   Max   Alloc  Alloc  Alloc  Need  Need  Need  
P0        7     5     3     0      1      0      7     4     3     
P1        3     2     2     2      0      0      1     2     2     
P2        9     0     2     3      0      2      6     0     0     
P3        2     2     2     2      1      1      0     1     1     
P4        4     3     3     0      0      2      4     3     1     

============================================================
RESULTADO: El sistema está en un ESTADO SEGURO
Secuencia segura: P1 -> P3 -> P4 -> P0 -> P2
============================================================
```

### Ejemplo 2: Estado Inseguro

El resultado de ejecutar el ejemplo inseguro es el siguiente:

```
============================================================
ESTADO ACTUAL DEL SISTEMA
============================================================

Total de recursos: [10, 5, 7]
Available: [1, 0, 1]

Proceso   Max   Max   Max   Alloc  Alloc  Alloc  Need  Need  Need
P0        8     4     3     4      2      2      4     2     1
P1        6     2     2     3      1      2      3     1     0
P2        3     3     3     2      2      2      1     1     1

============================================================
RESULTADO: El sistema está en un ESTADO INSEGURO
No existe una secuencia segura de ejecución.
============================================================
```

## Validaciones

El programa valida:
- Consistencia dimensional (cantidad de filas vs número de procesos).
- Consistencia de columnas (cantidad de recursos por fila vs número de recursos).
- Que la asignación no exceda el máximo declarado.
- Que la suma de asignaciones no exceda el total de recursos del sistema.
