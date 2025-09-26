#!/bin/bash

echo "========================================"
echo "  SUBIENDO PROYECTO JUST DANCE A GITHUB"
echo "========================================"
echo

echo "1. Inicializando repositorio Git..."
git init

echo
echo "2. Configurando repositorio remoto..."
git remote add origin https://github.com/EMARTINEZ1993/Proyecto_MachineLearniing.git

echo
echo "3. Agregando todos los archivos..."
git add .

echo
echo "4. Creando commit inicial..."
git commit -m "🕺 Just Dance - Proyecto Machine Learning Completo

✨ Características implementadas:
- 🤖 Detección de poses en tiempo real con MediaPipe
- 🎮 Sistema de 4 niveles de dificultad (Principiante a Extremo)
- 🎭 5 estilos de baile: Hip-Hop, Latino, Retro, K-Pop, Urbano
- 🎨 Avatar mejorado con renderizado realista y colores vibrantes
- 🔥 Poses extremas y acrobáticas para cada estilo
- ⚡ Transiciones dinámicas y sincronización musical
- 📊 Sistema de puntuación inteligente con tolerancia adaptativa
- 🎵 Integración de audio y efectos visuales

🚀 Tecnologías utilizadas:
- Python 3.8+
- MediaPipe para detección de poses
- Pygame para renderizado y juego
- OpenCV para procesamiento de video
- NumPy para cálculos matemáticos

🎯 Mejoras profesionales:
- Algoritmo de evaluación de poses mejorado
- Sistema de dificultad completamente configurable
- Poses acrobáticas y movimientos extremos
- Interfaz visual profesional con efectos
- Documentación completa y estructura organizada"

echo
echo "5. Subiendo al repositorio remoto..."
git branch -M main
git push -u origin main

echo
echo "========================================"
echo "  ✅ PROYECTO SUBIDO EXITOSAMENTE"
echo "========================================"
echo
echo "El proyecto Just Dance ha sido subido a:"
echo "https://github.com/EMARTINEZ1993/Proyecto_MachineLearniing"
echo
echo "Archivos incluidos:"
echo "- App.py (Aplicación principal)"
echo "- README.md (Documentación completa)"
echo "- create_music.py (Generador de música)"
echo "- requisitos.txt (Dependencias)"
echo "- .gitignore (Configuración Git)"
echo "- Archivos de audio (MP3/WAV)"
echo