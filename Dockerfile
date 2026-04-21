FROM python:3.12-slim

LABEL maintainer="CMP-4003"
LABEL description="Algoritmo del Banquero - CMP-4003 Deber 4"

WORKDIR /app

COPY banker.py .
COPY example.json .

# Ejecutar el programa con el ejemplo por defecto
CMD ["python3", "banker.py", "example.json"]
