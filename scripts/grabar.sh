#!/bin/bash
# Script para grabar audio desde el Behringer UCA222
# Uso: ./grabar.sh [duración_en_segundos] [nombre_archivo_sin_extensión]

# Parámetros por defecto
DURACION=${1:-600}  # 10 minutos por defecto
NOMBRE=${2:-$(date +%Y%m%d_%H%M%S)}  # Nombre basado en fecha/hora
DISPOSITIVO="hw:1,0"  # Ajusta según `arecord -l` (ej: card 1, device 0)
FRECUENCIA_MUESTREO=48000  # 48 kHz
CANALES=2  # Estéreo (usa 1 para mono)

# Crear directorio de grabaciones si no existe
mkdir -p ../grabaciones

# Grabar
echo "Grabando durante $DURACION segundos en ../grabaciones/$NOMBRE.wav..."
timeout $DURACION rec -D $DISPOSITIVO -r $FRECUENCIA_MUESTREO -c $CANALES ../grabaciones/$NOMBRE.wav

# Normalizar el audio (opcional)
sox ../grabaciones/$NOMBRE.wav ../grabaciones/${NOMBRE}_normalizado.wav norm -3

echo "Grabación finalizada: ../grabaciones/$NOMBRE.wav"
