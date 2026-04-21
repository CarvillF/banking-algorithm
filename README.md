# Algoritmo del Banquero - CMP-4003 Deber 4

## Miembros del Grupo

| Nombre | Contribución |
|--------|-------------|
| Miembro 1 | Implementación del algoritmo principal |
| Miembro 2 | Diseño de la interfaz y pruebas |
| Miembro 3 | Configuración de Docker y documentación |

> **Nota:** Reemplazar con los nombres reales de los miembros del grupo.

## Descripción

Implementación del **Algoritmo del Banquero** en Python. El programa determina si un sistema se encuentra en un **estado seguro** dada una asignación actual de recursos y los posibles pedidos máximos de cada proceso.

## Parámetros de Entrada

1. **Número de procesos** que compiten por recursos.
2. **Número de tipos de recursos** con que cuenta el sistema.
3. **Total de instancias** de cada tipo de recurso en el sistema.
4. **Matriz MAX**: máximo de instancias de cada tipo de recurso que cada proceso podría necesitar.
5. **Matriz ALLOCATION**: instancias de cada tipo de recurso ya asignadas a cada proceso.

## Parámetros de Salida

- **Estado del sistema**: SEGURO o INSEGURO
- **Secuencia segura**: orden de ejecución que garantiza que todos los procesos se completen (si el estado es seguro)
- **Estado detallado**: matrices Max, Allocation, Need y vector Available

## Cómo Usar el Programa

### Modo 1: Archivo JSON (Recomendado)

```bash
python3 banker.py ejemplo.json
```

El archivo JSON debe tener el siguiente formato:

```json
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
```

### Modo 2: Interactivo

```bash
python3 banker.py
```

El programa solicitará los datos por consola paso a paso.

### Ver ayuda

```bash
python3 banker.py --help
```

## Ejemplos de Uso

### Ejemplo 1: Estado Seguro

```bash
python3 banker.py example.json
```

**Salida esperada:**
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

Puedes crear un archivo que represente un estado inseguro modificando las asignaciones.

## Cómo Correr el Contenedor Docker

### 1. Construir la imagen

```bash
docker build -t bankers-algorithm .
```

### 2. Ejecutar con el ejemplo incluido

```bash
docker run bankers-algorithm
```

### 3. Ejecutar con tu propio archivo JSON

Primero, crea tu archivo JSON (por ejemplo, `mi_ejemplo.json`) y ejecuta:

```bash
docker run -v $(pwd)/mi_ejemplo.json:/app/mi_ejemplo.json bankers-algorithm python3 banker.py mi_ejemplo.json
```

### 4. Modo interactivo en el contenedor

```bash
docker run -it bankers-algorithm python3 banker.py
```

### Subir la imagen a Docker Hub

```bash
# Etiquetar la imagen
docker tag bankers-algorithm <tu-usuario>/bankers-algorithm:latest

# Subir a Docker Hub
docker push <tu-usuario>/bankers-algorithm:latest
```

## Estructura del Proyecto

```
bankers-algorithm/
├── banker.py          # Implementación principal
├── example.json       # Ejemplo de entrada
├── Dockerfile         # Configuración de Docker
├── .dockerignore      # Archivos a excluir de Docker
└── README.md          # Este archivo
```

## Requisitos

- Python 3.12+
- Docker (para ejecución en contenedor)

## Validaciones

El programa valida:
- Que el número de procesos y recursos sea mayor a 0
- Que la matriz Need no tenga valores negativos
- Que la suma de recursos asignados no exceda el total disponible
