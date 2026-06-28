#!/bin/bash
# Script para automatizar: grabación → transcripción → procesamiento
# Uso: ./automatizar.sh [duración_en_segundos] [idioma] [tarea_mistral]

# Parámetros por defecto
DURACION=${1:-600}  # 10 minutos por defecto
IDIOMA=${2:-Spanish}
TAREA=${3:-resumir}  # Tarea para Mistral: resumir, clasificar, etc.

# Paso 1: Grabar audio
echo "=== Paso 1: Grabando audio ==="
./grabar.sh $DURACION
ARCHIVO_WAV=$(ls -t ../grabaciones/*.wav | head -n 1)  # Último archivo grabado
echo "Archivo grabado: $ARCHIVO_WAV"

# Paso 2: Transcribir audio
echo "=== Paso 2: Transcribiendo audio ==="
python3 transcribir.py "$ARCHIVO_WAV" "$IDIOMA"
ARCHIVO_TXT="../transcripciones/$(basename "$ARCHIVO_WAV" .wav).txt"
echo "Archivo transcrito: $ARCHIVO_TXT"

# Paso 3: Procesar con Mistral
echo "=== Paso 3: Procesando con Mistral ==="
python3 procesar_mistral.py "$ARCHIVO_TXT" "$TAREA"

echo "=== Proceso completado ==="
