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
     ```bash
     sox audio.wav audio_filtrado.wav noisered noisered_profile 0.2
     ```
2. **Divide el audio en fragmentos**:
   - Whisper funciona mejor con archivos de **5-10 minutos**. Usa `ffmpeg` para dividir el audio:
     ```bash
     ffmpeg -i audio_largo.wav -f segment -segment_time 300 -c copy audio_%03d.wav
     ```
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
