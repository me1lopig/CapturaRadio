#!/usr/bin/env python3
# Script para procesar texto con la API de Mistral
# Uso: python3 procesar_mistral.py [archivo_txt] [tarea]
# Tareas disponibles: resumir, clasificar, extraer_frecuencias, extraer_indicativos, traducir

import os
import sys
from mistralai.client import MistralClient
from mistralai.models.chat_completion import ChatMessage

# Configuración de la API de Mistral
API_KEY = "TU_API_KEY"  # Reemplaza con tu API key de Mistral
client = MistralClient(api_key=API_KEY)

# Parámetros por defecto
ARCHIVO_TXT = sys.argv[1] if len(sys.argv) > 1 else None
TAREA = sys.argv[2] if len(sys.argv) > 2 else "resumir"
MODELO = "mistral-medium"  # Opciones: mistral-tiny, mistral-small, mistral-medium
DIRECTORIO_SALIDA = "../procesado"

# Crear subdirectorios si no existen
os.makedirs(os.path.join(DIRECTORIO_SALIDA, "resumenes"), exist_ok=True)
os.makedirs(os.path.join(DIRECTORIO_SALIDA, "clasificaciones"), exist_ok=True)
os.makedirs(os.path.join(DIRECTORIO_SALIDA, "extracciones"), exist_ok=True)

# Verificar que se proporcionó un archivo TXT
if not ARCHIVO_TXT:
    print("Uso: python3 procesar_mistral.py [archivo_txt] [tarea]")
    print("Tareas disponibles: resumir, clasificar, extraer_frecuencias, extraer_indicativos, traducir")
    sys.exit(1)

# Leer el archivo de texto
with open(ARCHIVO_TXT, "r", encoding="utf-8") as f:
    texto = f.read()

# Definir los prompts según la tarea
prompts = {
    "resumir": f"Resume el siguiente texto en menos de 100 palabras: {texto}",
    "clasificar": f"Clasifica el siguiente texto en una de estas categorías: noticias, conversación de radioaficionados, código Morse, música, otro. Responde solo con la categoría. {texto}",
    "extraer_frecuencias": f"Extrae todas las frecuencias en MHz mencionadas en el siguiente texto. Responde solo con una lista separada por comas. {texto}",
    "extraer_indicativos": f"Extrae todos los indicativos de radioaficionados (ej: EA1ABC) mencionados en el siguiente texto. Responde solo con una lista separada por comas. {texto}",
    "traducir": f"Traduce el siguiente texto al inglés: {texto}"
}

# Verificar que la tarea es válida
if TAREA not in prompts:
    print(f"Tarea no válida. Opciones: {', '.join(prompts.keys())}")
    sys.exit(1)

# Procesar el texto con Mistral
print(f"Procesando {ARCHIVO_TXT} con tarea: {TAREA}...")
response = client.chat(
    model=MODELO,
    messages=[
        ChatMessage(role="user", content=prompts[TAREA])
    ]
)
resultado = response.choices[0].message.content

# Guardar el resultado en el directorio correspondiente
nombre_sin_ext = os.path.splitext(os.path.basename(ARCHIVO_TXT))[0]
if TAREA == "resumir":
    archivo_salida = os.path.join(DIRECTORIO_SALIDA, "resumenes", f"{nombre_sin_ext}_resumen.txt")
elif TAREA == "clasificar":
    archivo_salida = os.path.join(DIRECTORIO_SALIDA, "clasificaciones", f"{nombre_sin_ext}_clase.txt")
else:
    archivo_salida = os.path.join(DIRECTORIO_SALIDA, "extracciones", f"{nombre_sin_ext}_{TAREA}.txt")

with open(archivo_salida, "w", encoding="utf-8") as f:
    f.write(resultado)

print(f"Resultado guardado en: {archivo_salida}")
print(f"Resultado:\n{resultado}")
