#!/usr/bin/env python3
"""Analizador de eventos de log.

Cada línea del archivo se interpreta como un evento.
El script acepta la ruta por argumento de línea de comandos o la solicita interactiva.
Devuelve un resumen con conteo de severidades y líneas mal formateadas.
"""

import argparse
import os
import re
from datetime import datetime

# Severidades válidas que el parser reconoce explícitamente.
SEVERITY_LEVELS = {"INFO", "WARNING", "ERROR"}


def obtener_ruta_archivo(ruta_archivo=None):
    """Obtiene y valida la ruta del archivo de eventos.

    La ruta puede llegar como argumento de línea de comandos o pedirse al usuario.
    """
    if ruta_archivo:
        ruta = ruta_archivo.strip()
    else:
        ruta = input("Ingrese la ruta del archivo a analizar: ").strip()

    if not ruta:
        raise ValueError("No se proporcionó ninguna ruta de archivo.")
    if not os.path.isfile(ruta):
        raise FileNotFoundError(f"El archivo no existe: {ruta}")
    return ruta


def validar_fecha(fecha_str):
    """Valida que la fecha tenga formato YYYY-MM-DD y sea una fecha real."""
    try:
        datetime.strptime(fecha_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def parsear_linea(linea):
    """Parsea una línea de evento e identifica su validez.

    Retorna un diccionario con:
    - valida: True si es un evento válido.
    - malformada: True si el formato es inválido.
    - severidad: nivel de severidad para eventos válidos.
    - fecha_valida: True/False si la fecha es válida o no.
    - mensaje: texto del evento.
    """
    linea = linea.strip()
    if not linea:
        # Las líneas vacías se ignoran y no se cuentan como eventos.
        return {"valida": False, "malformada": False, "mensaje": "línea vacía"}

    severity_match = re.match(r"^\s*\[([A-Z]+)\]", linea)
    if not severity_match:
        return {"valida": False, "malformada": True, "error": "Nivel de severidad inválido o ausente."}

    severidad = severity_match.group(1)
    if severidad not in SEVERITY_LEVELS:
        return {"valida": False, "malformada": True, "error": "Nivel de severidad no reconocido."}

    resto = linea[severity_match.end():].strip()
    if not resto:
        return {"valida": False, "malformada": True, "error": "No hay mensaje ni datos adicionales."}

    tokens = resto.split(maxsplit=1)
    posible_fecha = tokens[0]
    fecha_valida = None
    mensaje = None

    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", posible_fecha):
        # Si el primer token parece una fecha, se valida estrictamente.
        if validar_fecha(posible_fecha):
            fecha_valida = True
            mensaje = tokens[1].strip() if len(tokens) > 1 else ""
        else:
            # Si el token de fecha tiene estructura pero no es una fecha real,
            # la línea se marca como malformada.
            return {"valida": False, "malformada": True, "error": "Fecha inválida."}
    else:
        # Si no hay fecha válida al inicio, asumimos que el resto es el mensaje.
        fecha_valida = False
        mensaje = resto

    if not mensaje:
        # Un evento sin texto descriptivo se considera malformado.
        return {"valida": False, "malformada": True, "error": "Mensaje ausente."}

    return {
        "valida": True,
        "malformada": False,
        "severidad": severidad,
        "fecha_valida": fecha_valida,
        "mensaje": mensaje,
    }


def procesar_archivo(ruta):
    """Procesa todas las líneas del archivo y acumula estadísticas."""
    estadisticas = {
        "total_lineas": 0,
        "info": 0,
        "warning": 0,
        "error": 0,
        "malformadas": 0,
        "ignorar": 0,
    }

    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            resultado = parsear_linea(linea)
            if resultado.get("malformada"):
                estadisticas["total_lineas"] += 1
                estadisticas["malformadas"] += 1
            elif resultado.get("valida"):
                estadisticas["total_lineas"] += 1
                nivel = resultado["severidad"].lower()
                estadisticas[nivel] += 1
            else:
                estadisticas["ignorar"] += 1

    return estadisticas


def generar_resumen(estadisticas):
    """Imprime en consola el resumen del análisis de eventos."""
    total_validados = (
        estadisticas["info"]
        + estadisticas["warning"]
        + estadisticas["error"]
        + estadisticas["malformadas"]
    )

    print("\nResumen de análisis")
    print("-------------------")
    print(f"Total de líneas procesadas: {total_validados}")
    print(f"  INFO: {estadisticas['info']}")
    print(f"  WARNING: {estadisticas['warning']}")
    print(f"  ERROR: {estadisticas['error']}")
    print(f"Líneas mal formateadas o incompletas: {estadisticas['malformadas']}")
    if estadisticas["ignorar"] > 0:
        print(f"Líneas ignoradas (vacías o solo espacios): {estadisticas['ignorar']}")
    print("-------------------\n")

    # El total mostrado corresponde a las líneas que contribuyen al análisis.
    # Las líneas vacías no se agregan al total de eventos ni a la cuenta de malformadas.


def main():
    """Punto de entrada del script."""
    parser = argparse.ArgumentParser(description="Analiza un archivo de eventos y muestra un resumen.")
    parser.add_argument("ruta", nargs="?", help="Ruta del archivo de texto a analizar.")
    args = parser.parse_args()

    try:
        ruta = obtener_ruta_archivo(args.ruta)
        estadisticas = procesar_archivo(ruta)
        generar_resumen(estadisticas)
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
