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
