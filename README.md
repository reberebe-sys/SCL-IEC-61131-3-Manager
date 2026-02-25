# 🛠️ SCL Industrial Lab | IEC 61131-3 Manager

![Version](https://img.shields.io/badge/version-2.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688)
![Vite](https://img.shields.io/badge/Frontend-Vite-646CFF)

**SCL Industrial Lab** es una estación de trabajo avanzada diseñada para la generación, validación y gestión de programas en **Structured Control Language (SCL)** bajo el estándar **IEC 61131-3**, optimizada específicamente para entornos **Siemens TIA Portal**.

---

## 🚀 Características Principales

- **Analizador Sintáctico de Precisión**: Validación en tiempo real de reglas SCL (puntos y coma, integridad de bloques `IF/CASE/FOR`, directivas `REGION` y asignaciones compatibles Siemens `:=`).
- **Sintetizador de Estructuras**: Generador asistido de bloques funcionales (FB/FC) definiendo mapeos de E/S de forma visual.
- **Biblioteca Persistente**: Almacenamiento local mediante base de datos SQLite para gestionar tu propio acervo de bloques de control.
- **Exportación Inteligente**: Descarga directa de archivos `.scl` listos para ser importados mediante fuentes externas en TIA Portal.
- **Interfaz Hyper-Premium**: Entorno de ingeniería de alto contraste con estética industrial, diseñado para minimizar la fatiga visual.
- **Dossier Técnico**: Documentación integrada sobre la norma IEC 61131-3 para consulta rápida durante el desarrollo.

## 🛠️ Stack Tecnológico

- **Backend**: Python 3.12 + FastAPI (Motor de validación y API REST).
- **Frontend**: Vanilla JavaScript + Vite + CSS3 Avanzado (Glassmorphism & Engineering UI).
- **Base de Datos**: SQLite (Persistence Layer).
- **Normativa**: Cumplimiento estricto de IEC 61131-3.

## 📦 Instalación y Uso

### Requisitos Previos
- [Python 3.10+](https://www.python.org/)
- [Node.js 18+](https://nodejs.org/)

### Configuración del Sistema
1. Clona el repositorio:
   ```bash
   git clone https://github.com/reberebe-sys/SCL-IEC-61131-3-Manager.git
   cd SCL-IEC-61131-3-Manager
   ```

2. Ejecuta el script de arranque automatizado:
   ```powershell
   # En Windows
   .\run.ps1
   ```

3. Accede a la estación de trabajo:
   `http://localhost:5173`

---

## 🌐 Despliegue en GitHub Pages

Este repositorio cuenta con una versión de demostración (Dossier Técnico) alojada en GitHub Pages para consulta de la normativa sin necesidad de instalación local.

---

## ⚖️ Licencia

Este proyecto está bajo la Licencia MIT. Consúltalo para más detalles.

---
Desarrollado con ❤️ para la comunidad de **Automatización Industrial**.
