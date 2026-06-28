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

- **Usa `torch.float16`**:
  - Reduce el uso de memoria de la GPU.
- **Activa `device_map="auto"`**`:
  - Distribuye el modelo entre GPU y CPU si no hay suficiente VRAM.
- **Limita `max_new_tokens`**:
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
