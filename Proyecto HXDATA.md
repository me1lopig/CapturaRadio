# 📡 **Proyecto: Grabación y Procesamiento de Señales de Onda Corta**

**Objetivo**: Grabar señales de radio en onda corta (SW) usando el **XHDATA D-808** y el **Behringer UCA222**, procesarlas para transcripción, análisis y extracción de información con herramientas de código abierto y modelos de Mistral AI.

---

## 📅 **Hoja de Ruta (Timeline)**


| **Fase**                      | **Objetivos**                                                                            | **Duración estimada** | **Estado**  | **Notas**                             |
| ----------------------------- | ---------------------------------------------------------------------------------------- | --------------------- | ----------- | ------------------------------------- |
| **🛠️ Fase 1: Preparación**   | Adquirir materiales, configurar hardware y software base.                                | 1-2 semanas           | ⬜ Terminado | Radio, cables y U-Control disponibles |
| **🎤 Fase 2: Grabación**      | Configurar el sistema de grabación y probar con señales reales de onda corta.            | 1 semana              | ⬜ Pendiente |                                       |
| **💾 Fase 3: Procesamiento**  | Transcribir audio a texto y procesarlo con modelos de Mistral.                           | 1-2 semanas           | ⬜ Pendiente |                                       |
| **🤖 Fase 4: Automatización** | Crear scripts para automatizar grabación, transcripción y análisis.                      | 1 semana              | ⬜ Pendiente |                                       |
| **📊 Fase 5: Análisis**       | Analizar resultados, optimizar parámetros y documentar el proyecto.                      | 1 semana              | ⬜ Pendiente |                                       |
| **🚀 Fase 6: Despliegue**     | Implementar el sistema en producción (ej: grabaciones programadas, integración con n8n). | 1 semana              | ⬜ Pendiente |                                       |


---

## 📦 **Materiales y Hardware**

### **🔹 Hardware principal**


| **Componente**         | **Modelo**        | **Precio (2026)** | **Dónde comprar**                                                                  | **Notas**                                               |
| ---------------------- | ----------------- | ----------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------------- |
| Receptor de radio      | XHDATA D-808      | ~150-200 €        | [Amazon ES](https://www.amazon.es), [AliExpress](https://www.aliexpress.com)       | Incluye salida LINE OUT (3.5mm).                        |
| Interfaz de audio USB  | Behringer UCA222  | 30-45 €           | [Thomann](https://www.thomann.de), [Amazon ES](https://www.amazon.es)              | 24 bits, 48/96 kHz, LED de clip, salida de auriculares. |
| Cable de audio         | Jack 3.5mm → RCA  | 3-5 €             | [Amazon ES](https://www.amazon.es), [PCComponentes](https://www.pccomponentes.com) | Blindado para minimizar interferencias.                 |
| Ordenador              | Linux Mint (20.x) | -                 | -                                                                                  | Requisitos: USB 2.0+, 4GB RAM, 20GB disco libre.        |
| Auriculares (opcional) | Cualquier modelo  | -                 | -                                                                                  | Para monitorizar el audio en tiempo real.               |


### **🔹 Accesorios recomendados**


| **Accesorio**                 | **Modelo/Detalle**       | **Precio** | **Dónde comprar**                  | **Notas**                                                    |
| ----------------------------- | ------------------------ | ---------- | ---------------------------------- | ------------------------------------------------------------ |
| Adaptador Jack 6.35mm → 3.5mm | -                        | 3-5 €      | [Amazon ES](https://www.amazon.es) | Útil si usas auriculares profesionales.                      |
| Filtro de ruido               | -                        | -          | -                                  | Usar software (SoX) para reducir ruido en postprocesamiento. |
| Antena externa                | Ej: Antena de onda corta | 20-100 €   | [Amazon ES](https://www.amazon.es) | Mejora la recepción de señales débiles.                      |


---

## 💻 **Software y Herramientas**

### **🔹 Sistema Operativo**

- **Linux Mint 20.x o 21.x** (basado en Ubuntu).
  - **Ventajas**: Compatibilidad con drivers de audio, estabilidad, y herramientas de código abierto.

### **🔹 Herramientas de Grabación**


| **Herramienta** | **Propósito**                             | **Instalación**                | **Notas**                                                |
| --------------- | ----------------------------------------- | ------------------------------ | -------------------------------------------------------- |
| Audacity        | Grabación y edición de audio (GUI).       | `sudo apt install audacity`    | Ideal para grabación manual y edición.                   |
| SoX             | Grabación y procesamiento de audio (CLI). | `sudo apt install sox`         | Útil para automatización y procesamiento por lotes.      |
| FFmpeg          | Conversión de formatos de audio.          | `sudo apt install ffmpeg`      | Para convertir entre formatos (WAV, MP3, etc.).          |
| Pavucontrol     | Control de volumen y dispositivos.        | `sudo apt install pavucontrol` | Interfaz gráfica para ajustar niveles de entrada/salida. |


### **🔹 Herramientas de Transcripción**


| **Herramienta** | **Propósito**                       | **Instalación**                                         | **Notas**                                                                                                  |
| --------------- | ----------------------------------- | ------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Whisper         | Transcripción de audio a texto.     | `pip install git+https://github.com/openai/whisper.git` | Requiere `torch` y GPU para mejor rendimiento. Modelos: `tiny`, `base`, `small`, `medium`.                 |
| Vosk            | Transcripción offline (más ligero). | `pip install vosk`                                      | Ideal para sistemas con recursos limitados. Modelos en [Vosk Models](https://alphacephei.com/vosk/models). |
| Faster-Whisper  | Versión optimizada de Whisper.      | `pip install faster-whisper`                            | Más rápido que Whisper estándar. Requiere GPU.                                                             |


### **🔹 Herramientas de Procesamiento de Texto (Mistral AI)**


| **Herramienta**             | **Propósito**                                  | **Instalación**                                                  | **Notas**                                                                                           |
| --------------------------- | ---------------------------------------------- | ---------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| Mistral AI API              | Procesamiento de texto con modelos de Mistral. | `pip install mistralai`                                          | Requiere API key (gratis para pruebas). Modelos: `mistral-tiny`, `mistral-small`, `mistral-medium`. |
| Transformers (Hugging Face) | Ejecutar modelos de Mistral localmente.        | `pip install transformers sentencepiece accelerate`              | Requiere GPU (8GB+ VRAM) para modelos como `mistral-7b`.                                            |
| Local Mistral Models        | Modelos locales (ej: `mistral-7b`).            | Descargar desde [Hugging Face](https://huggingface.co/mistralai) | Ocupa ~14GB en disco. Requiere hardware potente.                                                    |


### **🔹 Herramientas para Análisis de Señales**


| **Herramienta**  | **Propósito**                                                | **Instalación**                        | **Notas**                                                |
| ---------------- | ------------------------------------------------------------ | -------------------------------------- | -------------------------------------------------------- |
| Fldigi           | Decodificación de señales digitales (CW, RTTY, PSK31, etc.). | `sudo apt install fldigi`              | Ideal para código Morse y modos digitales.               |
| QSSTV            | Decodificación de SSTV (Slow Scan TV).                       | `sudo apt install qsstv`               | Para decodificar imágenes transmitidas por radio.        |
| GQRX             | Análisis de espectro en tiempo real.                         | `sudo apt install gqrx`                | Requiere un dispositivo SDR (opcional para tu proyecto). |
| Python + Librosa | Análisis espectral con Python.                               | `pip install librosa matplotlib numpy` | Para análisis personalizado de frecuencias y tonos.      |


---

## 📁 **Estructura de Directorios del Proyecto**

```bash
onda_corta/
├── 📂 grabaciones/                  # Archivos de audio originales (WAV)
│   ├── 2026-06-27_030000_40m.wav   # Ejemplo: Grabación en 40m a las 3:00 AM
│   ├── 2026-06-27_040000_20m.wav   # Ejemplo: Grabación en 20m a las 4:00 AM
│   └── ...
│
├── 📂 transcripciones/             # Textos transcritos (TXT)
│   ├── 2026-06-27_030000_40m.txt
│   ├── 2026-06-27_040000_20m.txt
│   └── ...
│
├── 📂 procesado/                   # Resultados procesados
│   ├── 📂 resumenes/               # Resúmenes generados por Mistral
│   │   ├── 2026-06-27_030000_resumen.txt
│   │   └── ...
│   ├── 📂 clasificaciones/        # Clasificación de contenido
│   │   ├── 2026-06-27_030000_clase.txt
│   │   └── ...
│   └── 📂 extracciones/            # Información extraída (frecuencias, indicativos, etc.)
│       ├── 2026-06-27_030000_frecuencias.txt
│       └── ...
│
├── 📂 scripts/                     # Scripts para automatización
│   ├── 📄 grabar.sh                # Script para grabar audio con SoX
│   ├── 📄 transcribir.py           # Script para transcribir con Whisper
│   ├── 📄 procesar_mistral.py     # Script para procesar texto con Mistral API
│   ├── 📄 procesar_local.py        # Script para procesar texto con Mistral local
│   └── 📄 automatizar.sh           # Script para automatizar todo el flujo
│
├── 📂 perfiles/                    # Perfiles para herramientas (ej: ruido para SoX)
│   ├── noisered_profile            # Perfil de ruido para SoX
│   └── ...
│
├── 📂 docs/                        # Documentación del proyecto
│   ├── 📄 README.md                # Descripción general
│   ├── 📄 GUIA_CONFIGURACION.md    # Guía de configuración paso a paso
│   └── 📄 RESULTADOS.md             # Resultados y análisis
│
└── 📄 PROYECTO_ONDA_CORTA.md       # Esta hoja de ruta
```

---

## 📜 **Código y Scripts**

### **🔹 1. Script para grabar audio con SoX (`scripts/grabar.sh`)**

```bash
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
```

---

### **🔹 2. Script para transcribir audio con Whisper (`scripts/transcribir.py`)**

```python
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
```

---

### **🔹 3. Script para procesar texto con Mistral API (`scripts/procesar_mistral.py`)**

```python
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
```

---

### **🔹 4. Script para procesar texto con Mistral local (`scripts/procesar_local.py`)**

```python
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
```

---

### **🔹 5. Script para automatizar todo el flujo (`scripts/automatizar.sh`)**

```bash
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
```

---

## 📖 **Guías y Documentación**

### **🔹 1. Guía de Configuración Inicial (`docs/GUIA_CONFIGURACION.md`)**

```markdown
# 📖 Guía de Configuración Inicial

## 1. Instalación de Linux Mint
1. Descarga la última versión de **Linux Mint** desde [linuxmint.com](https://linuxmint.com/).
2. Crea un USB booteable con **Balena Etcher** o **Rufus**. 
3. Instala Linux Mint en tu ordenador (o usa una máquina virtual).

## 2. Instalación de dependencias
Abre una terminal y ejecuta:
```bash
# Actualizar el sistema
sudo apt update && sudo apt upgrade -y

# Instalar herramientas de audio
sudo apt install audacity sox ffmpeg pavucontrol -y

# Instalar Python y pip
sudo apt install python3 python3-pip python3-venv -y

# Instalar herramientas para radioaficionados
sudo apt install fldigi qsstv gqrx -y
```

## 3. Configuración del Behringer UCA222

1. Conecta el UCA222 al ordenador mediante USB.
2. Verifica que es reconocido:
  ```bash
   arecord -l
  ```
  &nbsp;
3. Ajusta el nivel de entrada con `alsamixer`:
  ```bash
   alsamixer
  ```
  - Selecciona el UCA222 con **F6**.
  - Ajusta el nivel de **Capture** con las flechas **↑/↓**.

## 4. Configuración del XHDATA D-808

1. Conecta la salida **LINE OUT** (3.5mm) del D-808 a las entradas **RCA IN** del UCA222.
2. Enciende el D-808 y sintoniza una estación en onda corta (ej: 7.100 MHz en 40m).
3. Ajusta el **volumen** del D-808 al **70-80%**.
4. Ajusta el **ancho de banda (BW)** según la señal:
  - **1 kHz**: Código Morse (CW).
  - **2.3 kHz**: AM (voz).
  - **3 kHz**: SSB (voz).
5. Desactiva el **AGC** (`AGC OFF`) para señales débiles.

## 5. Prueba de grabación

1. Abre **Audacity** y selecciona el UCA222 como dispositivo de grabación.
2. Haz clic en el botón de **Monitorizar entrada** y ajusta el nivel de señal.
3. Graba un fragmento de 1 minuto y verifica la calidad.

```

---

### **🔹 2. Guía de Uso de Whisper (`docs/WHISPER_GUIA.md`)**

```markdown
# 🎤 Guía de Uso de Whisper

## 1. Instalación
1. Crea un entorno virtual para Whisper:
   ```bash
   python3 -m venv whisper_env
   source whisper_env/bin/activate
```

2. Instala Whisper y sus dependencias:
  ```bash
   pip install git+https://github.com/openai/whisper.git
   pip install torch
  ```
  - **Nota**: Si tienes una **GPU NVIDIA**, instala `torch` con soporte para CUDA:
    ```bash
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
    ```

## 2. Modelos disponibles

Whisper ofrece varios modelos, ordenados por tamaño y precisión:


| Modelo | Tamaño (GB) | Requisitos de RAM | Velocidad (CPU)      | Precisión | Uso recomendado                 |
| ------ | ----------- | ----------------- | -------------------- | --------- | ------------------------------- |
| tiny   | ~0.1 GB     | 2 GB              | Rápido               | Baja      | Pruebas rápidas                 |
| base   | ~0.1 GB     | 4 GB              | Medio                | Media     | Grabaciones cortas              |
| small  | ~0.5 GB     | 8 GB              | Lento                | Alta      | **Recomendado para onda corta** |
| medium | ~1.5 GB     | 16 GB             | Muy lento            | Muy alta  | Grabaciones largas              |
| large  | ~3 GB       | 32 GB             | Extremadamente lento | Máxima    | Solo si tienes GPU              |


## 3. Transcribir un archivo de audio

### Comando básico:

```bash
whisper archivo.wav --model small --language Spanish
```

- `--model`: Modelo a usar (`tiny`, `base`, `small`, `medium`, `large`).
- `--language`: Idioma del audio (`Spanish`, `English`, etc.).
- `--output_dir`: Directorio de salida (por defecto: mismo directorio que el archivo).
- `--output_format`: Formato de salida (`txt`, `json`, `srt`, etc.).

### Ejemplo completo:

```bash
whisper ../grabaciones/2026-06-27_030000.wav \
  --model small \
  --language Spanish \
  --output_dir ../transcripciones/ \
  --output_format txt
```

## 4. Consejos para mejorar la transcripción

1. **Reduce el ruido**:
  - Usa SoX para filtrar el audio antes de transcribir:
2. **Divide el audio en fragmentos**:
  - Whisper funciona mejor con archivos de **5-10 minutos**. Usa `ffmpeg` para dividir el audio:
3. **Usa el modelo adecuado**:
  - Para **onda corta (voz en AM/SSB)**, el modelo `small` es un buen equilibrio entre precisión y velocidad.
  - Si tienes **GPU**, usa `medium` para mejor precisión.

## 5. Solución de problemas


| Problema              | Causa                        | Solución                                                       |
| --------------------- | ---------------------------- | -------------------------------------------------------------- |
| Whisper no se instala | Falta `git` o `python3-venv` | `sudo apt install git python3-venv`                            |
| Error de CUDA         | `torch` no detecta la GPU    | Instala `torch` con soporte para CUDA (ver arriba).            |
| Transcripción lenta   | Usando CPU                   | Usa un modelo más pequeño (`tiny` o `base`) o divide el audio. |
| Error de memoria      | Modelo demasiado grande      | Usa un modelo más pequeño o aumenta la RAM.                    |


```

---

### **🔹 3. Guía de Uso de Mistral AI (`docs/MISTRAL_GUIA.md`)**

```markdown
# 🤖 Guía de Uso de Mistral AI

## 1. Opción A: Usar la API de Mistral
### 1.1. Registrarse en Mistral AI
1. Ve a [Mistral AI Platform](https://console.mistral.ai/).
2. Crea una cuenta (gratis).
3. Genera una **API key** en la sección de ajustes.

### 1.2. Instalar la librería
```bash
pip install mistralai
```

### 1.3. Ejemplo de uso

```python
from mistralai.client import MistralClient
from mistralai.models.chat_completion import ChatMessage

client = MistralClient(api_key="TU_API_KEY")

response = client.chat(
    model="mistral-medium",
    messages=[
        ChatMessage(role="user", content="Resume este texto en 50 palabras: [tu texto aquí]")
    ]
)
print(response.choices[0].message.content)
```

### 1.4. Modelos disponibles en la API


| Modelo         | Precio (2026)            | Uso recomendado                  |
| -------------- | ------------------------ | -------------------------------- |
| mistral-tiny   | ~0.25 €/millón de tokens | Pruebas rápidas                  |
| mistral-small  | ~0.70 €/millón de tokens | Tareas simples                   |
| mistral-medium | ~2.00 €/millón de tokens | **Recomendado para tu proyecto** |
| mistral-large  | ~4.00 €/millón de tokens | Tareas complejas                 |


### 1.5. Consejos para ahorrar tokens

- **Usa prompts claros y concisos**:
  - ❌ "Haz un resumen de este texto."
  - ✅ "Resume el siguiente texto en menos de 50 palabras: [texto]."
- **Divide el texto en fragmentos**:
  - Si el texto es muy largo, divídelo en partes de **500-1000 palabras** y procesa cada fragmento por separado.
- **Usa modelos más pequeños**:
  - Para tareas simples (ej: clasificación), usa `mistral-small` en lugar de `mistral-medium`.

---

## 2. Opción B: Ejecutar Mistral localmente

### 2.1. Requisitos

- **GPU con 8GB+ VRAM** (recomendado para `mistral-7b`).
- **20-30GB de RAM** (si usas CPU, será muy lento).
- **14GB de espacio en disco** (para el modelo `mistral-7b`).

### 2.2. Instalación

```bash
# Instalar dependencias
pip install transformers sentencepiece accelerate

# Descargar el modelo (ej: mistral-7b)
git lfs install
git clone https://huggingface.co/mistralai/Mistral-7B-v0.1
```

### 2.3. Ejemplo de uso

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

model_name = "mistralai/Mistral-7B-v0.1"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float16,
    device_map="auto"  # Usa GPU si está disponible
)

inputs = tokenizer("Resume este texto en 50 palabras: [tu texto aquí]", return_tensors="pt").to("cuda")
outputs = model.generate(**inputs, max_new_tokens=200)
print(tokenizer.decode(outputs[0], skip_special_tokens=True))
```

### 2.4. Modelos locales recomendados


| Modelo              | Tamaño | Requisitos | Uso recomendado                  |
| ------------------- | ------ | ---------- | -------------------------------- |
| mistral-7b          | ~14GB  | GPU 8GB+   | **Recomendado para tu proyecto** |
| mistral-7b-instruct | ~14GB  | GPU 8GB+   | Mejor para instrucciones         |
| llama-2-7b          | ~14GB  | GPU 8GB+   | Alternativa a Mistral            |


### 2.5. Consejos para optimizar el rendimiento

- **Usa `torch.float16**`:
  - Reduce el uso de memoria de la GPU.
- **Activa `device_map="auto"**`:
  - Distribuye el modelo entre GPU y CPU si no hay suficiente VRAM.
- **Limita `max_new_tokens**`:
  - Para resúmenes, usa `max_new_tokens=100-200`.

---

## 3. Tareas comunes con Mistral


| Tarea               | Prompt                                                                                                                  | Modelo recomendado |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------- | ------------------ |
| Resumir             | "Resume el siguiente texto en menos de 100 palabras: [texto]."                                                          | mistral-medium     |
| Clasificar          | "Clasifica el siguiente texto en: noticias, conversación, código Morse, música, otro. [texto]."                         | mistral-small      |
| Extraer frecuencias | "Extrae todas las frecuencias en MHz mencionadas en el texto. Responde solo con una lista separada por comas. [texto]." | mistral-medium     |
| Extraer indicativos | "Extrae todos los indicativos de radioaficionados (ej: EA1ABC) mencionados en el texto. [texto]."                       | mistral-medium     |
| Traducir            | "Traduce el siguiente texto al inglés: [texto]."                                                                        | mistral-medium     |


```

---

## 📁 **Plantilla para `RESULTADOS.md`**

```markdown
# 📊 Resultados del Proyecto

## 📅 Fecha: [YYYY-MM-DD]
## 🎯 Objetivo: [Ej: Grabar y procesar señales de 40m]

---

## 📌 Grabaciones Realizadas

| **Archivo** | **Frecuencia** | **Hora** | **Duración** | **Tipo de señal** | **Calidad** |
|-------------|----------------|----------|--------------|-------------------|-------------|
| 2026-06-27_030000.wav | 7.100 MHz | 03:00 | 10 min | SSB (LSB) | Alta |
| 2026-06-27_040000.wav | 14.200 MHz | 04:00 | 10 min | AM | Media |

---

## 🔊 Transcripciones

| **Archivo** | **Texto transcrito** | **Precisión** | **Notas** |
|-------------|----------------------|---------------|-----------|
| 2026-06-27_030000.txt | "EA1ABC de EA2XYZ, ¿me recibes? Sí, te recibo con señal 59 en Madrid." | 95% | Voz clara. |
| 2026-06-27_040000.txt | "Noticias internacionales: [texto]..." | 85% | Ruido de fondo. |

---

## 🤖 Procesamiento con Mistral

| **Archivo** | **Tarea** | **Resultado** | **Modelo usado** |
|-------------|-----------|---------------|------------------|
| 2026-06-27_030000.txt | Resumen | "Contacto entre EA1ABC y EA2XYZ en 40m con señal 59." | mistral-medium |
| 2026-06-27_030000.txt | Extraer indicativos | "EA1ABC, EA2XYZ" | mistral-medium |
| 2026-06-27_040000.txt | Clasificar | "noticias" | mistral-small |

---

## 📈 Análisis

### **Calidad de audio**
- **SNR promedio**: 85 dB (objetivo: >80 dB).
- **Distorsión**: <0.1% (aceptable).

### **Precisión de transcripción**
- **Whisper (small)**: 90-95% para voz clara.
- **Whisper (medium)**: 95-98% para voz clara.

### **Rendimiento**
- **Tiempo de transcripción (CPU)**: 2x la duración del audio.
- **Tiempo de procesamiento (Mistral API)**: <1 segundo por prompt.

---

## 🔍 Hallazgos
1. **El modelo `small` de Whisper es suficiente** para la mayoría de las grabaciones de onda corta.
2. **El UCA222 ofrece mejor SNR** que el UCA202, lo que mejora la calidad de las transcripciones.
3. **Mistral API es más rápido** que ejecutar modelos locales, pero tiene un coste.
4. **Las señales en 40m (7 MHz) tienen menos ruido** que las de 20m (14 MHz) en las pruebas realizadas.

---

## 🎯 Mejoras para el futuro
- [ ] Probar el modelo `medium` de Whisper para señales con ruido.
- [ ] Implementar un sistema de **detección automática de frecuencias** usando Python + `librosa`.
- [ ] Integrar **Fldigi** para decodificar señales digitales (CW, RTTY) automáticamente.
- [ ] Usar **n8n** para automatizar el flujo completo (grabación → transcripción → procesamiento).
```

---

## 🏆 **Checklist de Finalización**

- Adquirir hardware (UCA222, cable Jack 3.5mm → RCA).
- Configurar Linux Mint y dependencias.
- Probar conexión entre XHDATA D-808 y UCA222.
- Grabar y verificar calidad de audio.
- Instalar y probar Whisper.
- Instalar y probar Mistral (API o local).
- Crear scripts de automatización (`grabar.sh`, `transcribir.py`, `procesar_mistral.py`).
- Procesar 5-10 grabaciones de prueba.
- Documentar resultados en `RESULTADOS.md`.
- Optimizar parámetros (modelos, prompts, etc.).
- Implementar grabaciones programadas con `cron`.
- (Opcional) Integrar con n8n.

---

## 📞 **Contacto y Soporte**

- **Autor**: German Lopez
- **Organización**: German Lopez
- **Correo**: [[tu@email.com](mailto:tu@email.com)]
- **Repositorio**: [GitHub/GitLab] (opcional)
- **Foro de discusión**: [Enlace a foro o grupo de Telegram] (opcional)

---

## 📜 **Licencia**

Este proyecto está bajo la licencia **MIT**. Puedes usar, modificar y distribuir el código libremente, siempre que incluyas el aviso de copyright y la licencia.

---

## 🙏 **Agradecimientos**

- A la comunidad de **radioaficionados** por su apoyo y recursos.
- A **Mistral AI** por proporcionar modelos de lenguaje avanzados.
- A los desarrolladores de **Whisper**, **SoX** y otras herramientas de código abierto.