# CapturaRadio

**Grabación y procesamiento de emisiones de radio en onda corta (SW)** usando el receptor **XHDATA D-808** y la interfaz de audio **Behringer UCA222**, con herramientas de código abierto y modelos de **Mistral AI** para transcripción y análisis.

---

## 📌 Estado del Proyecto
- **Fase actual**: [Fase 2: Grabación](Proyecto%20HXDATA.md#%EF%B8%8F-hoja-de-ruta-timeline) (Configuración del sistema de grabación).
- **Documentación**: 📖 [Ver hoja de ruta detallada](Proyecto%20HXDATA.md).

---

## 🚀 Cómo Empezar

### Requisitos Previos
- **Hardware**:
  - Receptor de radio: **XHDATA D-808** (o similar con salida LINE OUT).
  - Interfaz de audio USB: **Behringer UCA222** (o equivalente).
  - Cable de audio: **Jack 3.5mm → RCA** (blindado).
  - Ordenador con **Linux Mint 20.x/21.x** (recomendado) o cualquier sistema con soporte para ALSA.

- **Software**:
  - Python 3.8+.
  - Herramientas de audio: `sox`, `ffmpeg`, `audacity`.
  - Librerías de Python: Ver [requirements.txt](requirements.txt).

### Instalación
1. **Clonar el repositorio**:
   ```bash
   git clone https://github.com/me1lopig/CapturaRadio.git
   cd CapturaRadio
   ```

2. **Instalar dependencias del sistema** (Linux Mint/Ubuntu):
   ```bash
   sudo apt update && sudo apt upgrade -y
   sudo apt install sox ffmpeg audacity pavucontrol python3-pip python3-venv -y
   ```

3. **Configurar el entorno virtual de Python**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Configurar el hardware**:
   - Conecta el **XHDATA D-808** al **Behringer UCA222** usando el cable Jack 3.5mm → RCA.
   - Conecta el UCA222 al ordenador mediante USB.
   - Verifica que el dispositivo sea reconocido:
     ```bash
     arecord -l
     ```
   - Ajusta los niveles de entrada con `alsamixer`:
     ```bash
     alsamixer
     ```

---

## 📂 Estructura del Proyecto
```bash
CapturaRadio/
├── README.md                  # Este archivo.
├── Proyecto HXDATA.md         # Hoja de ruta y documentación detallada.
├── LICENSE                   # Licencia Apache 2.0.
├── requirements.txt          # Dependencias de Python.
├── grabaciones/              # Archivos de audio originales (WAV).
├── transcripciones/          # Textos transcritos (TXT).
├── procesado/                # Resultados procesados.
│   ├── resumenes/            # Resúmenes generados por Mistral.
│   ├── clasificaciones/     # Clasificación de contenido.
│   └── extracciones/         # Información extraída (frecuencias, indicativos).
├── scripts/                  # Scripts para automatización.
│   ├── grabar.sh             # Grabación con SoX.
│   ├── transcribir.py        # Transcripción con Whisper.
│   ├── procesar_mistral.py   # Procesamiento con Mistral API.
│   ├── procesar_local.py     # Procesamiento con Mistral local.
│   └── automatizar.sh        # Automatización del flujo completo.
├── perfiles/                 # Perfiles para herramientas (ej: ruido para SoX).
└── docs/                     # Documentación adicional.
    ├── GUIA_CONFIGURACION.md # Guía de configuración inicial.
    ├── WHISPER_GUIA.md        # Guía de uso de Whisper.
    ├── MISTRAL_GUIA.md        # Guía de uso de Mistral AI.
    └── RESULTADOS.md          # Plantilla para documentar resultados.
```

---

## 🛠️ Scripts Disponibles

| Script | Descripción | Uso |
|--------|-------------|-----|
| `grabar.sh` | Graba audio desde el Behringer UCA222 usando SoX. | `./scripts/grabar.sh [duración] [nombre]` |
| `transcribir.py` | Transcribe audio a texto usando Whisper. | `python3 scripts/transcribir.py [archivo_wav] [idioma]` |
| `procesar_mistral.py` | Procesa texto con la API de Mistral (resumir, clasificar, etc.). | `python3 scripts/procesar_mistral.py [archivo_txt] [tarea]` |
| `procesar_local.py` | Procesa texto con Mistral local (requiere GPU). | `python3 scripts/procesar_local.py [archivo_txt] [tarea]` |
| `automatizar.sh` | Automatiza el flujo completo: grabación → transcripción → procesamiento. | `./scripts/automatizar.sh [duración] [idioma] [tarea]` |

---

## 📚 Documentación
- **[Proyecto HXDATA.md](Proyecto%20HXDATA.md)**: Hoja de ruta, hardware, software, y ejemplos de código.
- **[Guía de Configuración](docs/GUIA_CONFIGURACION.md)**: Pasos para configurar el hardware y software.
- **[Guía de Whisper](docs/WHISPER_GUIA.md)**: Instalación y uso de Whisper para transcripción.
- **[Guía de Mistral AI](docs/MISTRAL_GUIA.md)**: Cómo usar la API de Mistral o modelos locales.

---

## 🤝 Contribuir
1. Haz un **fork** del repositorio.
2. Crea una rama para tu contribución (`git checkout -b feature/nueva-funcionalidad`).
3. Realiza tus cambios y haz **commit** (`git commit -m "Añade nueva funcionalidad"`).
4. Sube tus cambios (`git push origin feature/nueva-funcionalidad`).
5. Abre un **Pull Request** en GitHub.

---

## 📜 Licencia
Este proyecto está bajo la **Licencia Apache 2.0**. Consulta el archivo [LICENSE](LICENSE) para más detalles.

---

## 📧 Contacto
- **Autor**: German Lopez
- **Correo**: [tu@email.com](mailto:tu@email.com)
- **Repositorio**: [GitHub - CapturaRadio](https://github.com/me1lopig/CapturaRadio)
