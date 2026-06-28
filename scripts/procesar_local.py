#!/usr/bin/env python3
# Script para procesar texto con Mistral local (mistral-7b)
# Requiere: GPU con 8GB+ VRAM o CPU (lento)
# Uso: python3 procesar_local.py [archivo_txt] [tarea]

import os
import sys
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Parámetros por defecto
ARCHIVO_TXT = sys.argv[1] if len(sys.argv) > 1 else None
TAREA = sys.argv[2] if len(sys.argv) > 2 else "resumir"
MODELO = "mistralai/Mistral-7B-v0.1"
DIRECTORIO_SALIDA = "../procesado"

# Crear subdirectorios si no existen
os.makedirs(os.path.join(DIRECTORIO_SALIDA, "resumenes"), exist_ok=True)
os.makedirs(os.path.join(DIRECTORIO_SALIDA, "clasificaciones"), exist_ok=True)
os.makedirs(os.path.join(DIRECTORIO_SALIDA, "extracciones"), exist_ok=True)

# Verificar que se proporcionó un archivo TXT
if not ARCHIVO_TXT:
    print("Uso: python3 procesar_local.py [archivo_txt] [tarea]")
    print("Tareas disponibles: resumir, clasificar, extraer_frecuencias, extraer_indicativos, traducir")
    sys.exit(1)

# Cargar el modelo y el tokenizer (solo la primera vez)
print("Cargando modelo Mistral-7B (esto puede tardar unos minutos)...")
tokenizer = AutoTokenizer.from_pretrained(MODELO)
model = AutoModelForCausalLM.from_pretrained(
    MODELO,
    torch_dtype=torch.float16,
    device_map="auto"  # Usa GPU si está disponible
)

# Leer el archivo de texto
with open(ARCHIVO_TXT, "r", encoding="utf-8") as f:
    texto = f.read()

# Definir los prompts según la tarea
prompts = {
    "resumir": f"""Resume el siguiente texto en menos de 100 palabras:
{texto}""",
    "clasificar": f"""Clasifica el siguiente texto en una de estas categorías: noticias, conversación de radioaficionados, código Morse, música, otro. Responde solo con la categoría.
{texto}""",
    "extraer_frecuencias": f"""Extrae todas las frecuencias en MHz mencionadas en el siguiente texto. Responde solo con una lista separada por comas.
{texto}""",
    "extraer_indicativos": f"""Extrae todos los indicativos de radioaficionados (ej: EA1ABC) mencionados en el siguiente texto. Responde solo con una lista separada por comas.
{texto}""",
    "traducir": f"""Traduce el siguiente texto al inglés:
{texto}"""
}

# Verificar que la tarea es válida
if TAREA not in prompts:
    print(f"Tarea no válida. Opciones: {', '.join(prompts.keys())}")
    sys.exit(1)

# Generar el resultado
print(f"Procesando {ARCHIVO_TXT} con tarea: {TAREA}...")
inputs = tokenizer(prompts[TAREA], return_tensors="pt").to("cuda" if torch.cuda.is_available() else "cpu")
outputs = model.generate(**inputs, max_new_tokens=200)
resultado = tokenizer.decode(outputs[0], skip_special_tokens=True)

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
