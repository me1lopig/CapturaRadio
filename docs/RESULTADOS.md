# 📊 Resultados del Proyecto

## 📅 Fecha: [YYYY-MM-DD]
## 🌍 Objetivo: [Ej: Grabar y procesar señales de 40m]

---

## 🎙️ Grabaciones Realizadas

| **Archivo** | **Frecuencia** | **Hora** | **Duración** | **Tipo de señal** | **Calidad** |
|-------------|----------------|----------|--------------|-------------------|-------------|
| 2026-06-27_030000.wav | 7.100 MHz | 03:00 | 10 min | SSB (LSB) | Alta |
| 2026-06-27_040000.wav | 14.200 MHz | 04:00 | 10 min | AM | Media |

---

## 📝 Transcripciones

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

## 🌱 Mejoras para el futuro
- [ ] Probar el modelo `medium` de Whisper para señales con ruido.
- [ ] Implementar un sistema de **detección automática de frecuencias** usando Python + `librosa`.
- [ ] Integrar **Fldigi** para decodificar señales digitales (CW, RTTY) automáticamente.
- [ ] Usar **n8n** para automatizar el flujo completo (grabación → transcripción → procesamiento).
