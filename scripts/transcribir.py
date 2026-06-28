#!/usr/bin/env python3
# Script para transcribir audio a texto usando Whisper
# Uso: python3 transcribir.py [archivo_wav] [idioma]

import subprocess
import os
import sys

# Parámetros por defecto
ARCHIVO_WAV = sys.argv[1] if len(sys.argv) > 1 else None
IDIOMA = sys.argv[2] if len(sys.argv) > 2 else "Spanish"
MODELO = "small"  # Opciones: tiny, base, small, medium, large
DIRECTORIO_SALIDA = "../transcripciones"

# Crear directorio de transcripciones si no existe
os.makedirs(DIRECTORIO_SALIDA, exist_ok=True)

# Verificar que se proporcionó un archivo WAV
if not ARCHIVO_WAV:
    print("Uso: python3 transcribir.py [archivo_wav] [idioma]")
    print("Ejemplo: python3 transcribir.py ../grabaciones/2026-06-27_030000.wav Spanish")
    sys.exit(1)

# Nombre del archivo de salida (sin extensión)
nombre_sin_ext = os.path.splitext(os.path.basename(ARCHIVO_WAV))[0]
archivo_salida = os.path.join(DIRECTORIO_SALIDA, f"{nombre_sin_ext}.txt")

# Comando de Whisper
comando = [
    "whisper",
    ARCHIVO_WAV,
    "--model", MODELO,
    "--language", IDIOMA,
    "--output_dir", DIRECTORIO_SALIDA,
    "--output_format", "txt"
]

# Ejecutar el comando
print(f"Transcribiendo {ARCHIVO_WAV} con modelo {MODELO} (idioma: {IDIOMA})...")
subprocess.run(comando, check=True)

# Renombrar el archivo de salida (Whisper añade el modelo al nombre)
archivo_generado = os.path.join(DIRECTORIO_SALIDA, f"{nombre_sin_ext}.txt")
if os.path.exists(archivo_generado):
    print(f"Transcripción guardada en: {archivo_generado}")
else:
    # Buscar el archivo generado por Whisper (puede tener otro nombre)
    archivos = os.listdir(DIRECTORIO_SALIDA)
    for archivo in archivos:
        if nombre_sin_ext in archivo and archivo.endswith(".txt"):
            os.rename(
                os.path.join(DIRECTORIO_SALIDA, archivo),
                archivo_generado
            )
            print(f"Transcripción guardada en: {archivo_generado}")
            break
