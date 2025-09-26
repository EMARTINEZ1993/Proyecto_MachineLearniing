# 🕺 Just Dance - Proyecto Machine Learning 💃

Un juego interactivo de baile que utiliza **MediaPipe** y **Machine Learning** para detectar poses corporales en tiempo real y evaluar tu rendimiento de baile.

## 🎯 Características Principales

### 🤖 Tecnología Avanzada
- **Detección de Poses en Tiempo Real**: Utiliza MediaPipe para capturar 33 puntos de referencia corporales
- **Evaluación Inteligente**: Algoritmo de Machine Learning que compara poses con precisión
- **Procesamiento de Video**: Análisis en tiempo real de movimientos corporales

### 🎮 Sistema de Juego Profesional
- **4 Niveles de Dificultad**:
  - 🟢 **Principiante** (100 BPM) - Tolerancia alta para aprender
  - 🟡 **Intermedio** (120 BPM) - Desafío moderado
  - 🔴 **Profesional** (140 BPM) - Precisión requerida
  - 🟣 **Extremo** (160 BPM) - Máximo desafío

### 🎭 Estilos de Baile
- **Hip-Hop**: Poses urbanas y acrobáticas
- **Latino**: Salsa, bachata y tango
- **Retro**: Disco, moonwalk y thriller
- **K-Pop**: Movimientos modernos y dinámicos
- **Urbano**: Krump, popping y locking

### 🎨 Avatar Mejorado
- **Renderizado Realista**: Colores vibrantes y diferenciados
- **Anatomía Detallada**: Torso, brazos, piernas con colores únicos
- **Efectos Visuales**: Articulaciones destacadas y efectos de brillo
- **Visualización Profesional**: Líneas gruesas y puntos de referencia claros

## 🚀 Instalación y Configuración

### Requisitos del Sistema
```bash
Python 3.8+
Cámara web funcional
Micrófono (opcional)
```

### Instalación de Dependencias
```bash
pip install -r requisitos.txt
```

### Dependencias Principales
- `pygame`: Motor de juego y renderizado
- `mediapipe`: Detección de poses corporales
- `opencv-python`: Procesamiento de video
- `numpy`: Cálculos matemáticos
- `scipy`: Análisis de señales de audio

## 🎮 Cómo Jugar

### Controles del Juego
- **ESPACIO**: Jugar/Pausar
- **← →**: Cambiar estilo de baile
- **1-4**: Cambiar nivel de dificultad
- **R**: Reiniciar juego
- **Q**: Salir

### Instrucciones de Juego
1. **Posiciónate** frente a la cámara con buena iluminación
2. **Selecciona** tu estilo de baile favorito
3. **Elige** el nivel de dificultad apropiado
4. **Imita** las poses que aparecen en pantalla
5. **Gana puntos** por precisión y timing

## 🏗️ Arquitectura del Proyecto

### Estructura de Archivos
```
📁 Proyecto_MachineLearniing/
├── 📄 App.py                    # Aplicación principal
├── 📄 create_music.py           # Generador de música
├── 📄 requisitos.txt           # Dependencias
├── 🎵 song.wav                 # Música de fondo
├── 🎵 Caliente - Cheka Official Vídeo.mp3
└── 📄 README.md                # Documentación
```

### Componentes Principales

#### 🧠 Sistema de Detección de Poses
```python
# Utiliza MediaPipe para detectar 33 puntos corporales
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(
    static_image_mode=False,
    model_complexity=1,
    enable_segmentation=False,
    min_detection_confidence=0.5
)
```

#### 📊 Algoritmo de Evaluación
- **Cálculo de Similitud**: Compara distancias entre puntos de referencia
- **Tolerancia Adaptativa**: Ajustada según el nivel de dificultad
- **Ponderación Inteligente**: Diferentes pesos para distintas partes del cuerpo

#### 🎨 Sistema de Renderizado
- **Avatar Colorido**: Representación visual mejorada del jugador
- **Efectos Visuales**: Partículas y animaciones de puntuación
- **UI Responsiva**: Interfaz adaptativa y profesional

## 🎯 Poses Extremas y Acrobáticas

### Hip-Hop Extremo
- **Flare Extremo**: Movimiento acrobático avanzado
- **Air Track Pro**: Salto con rotación completa

### Latino Acrobático
- **Salsa Acrobática**: Combinación de salsa con acrobacias
- **Tango Extremo**: Movimientos dramáticos y complejos

### Urbano Profesional
- **Krump Extremo**: Movimientos explosivos y agresivos
- **Popping Extremo**: Contracciones musculares precisas
- **Locking Pro**: Bloqueos y desbloqueos rápidos

## 🔧 Configuración Avanzada

### Ajuste de Dificultad
```python
DIFFICULTY_LEVELS = {
    'Principiante': {
        'bpm': 100,
        'pose_beats': 4,
        'transition_beats': 1,
        'tolerance': 0.25,
        'color': (0, 255, 0)
    },
    # ... más niveles
}
```

### Personalización de Poses
Las poses se definen como diccionarios con coordenadas de 33 puntos de referencia corporales, permitiendo crear nuevos movimientos y estilos.

## 🎵 Sistema de Audio

### Características de Audio
- **Sincronización Musical**: Poses sincronizadas con el ritmo
- **Múltiples Formatos**: Soporte para MP3, WAV
- **Control de Volumen**: Ajuste dinámico del audio
- **Efectos de Sonido**: Feedback auditivo para acciones

## 📈 Sistema de Puntuación

### Métricas de Evaluación
- **Precisión de Pose**: Exactitud en la imitación
- **Timing**: Sincronización con la música
- **Consistencia**: Mantenimiento de la calidad
- **Bonus de Dificultad**: Puntos extra por nivel alto

### Efectos Visuales de Puntuación
- **Partículas de Éxito**: Explosiones coloridas
- **Texto Animado**: Feedback visual inmediato
- **Colores Dinámicos**: Indicadores de rendimiento

## 🚀 Mejoras Futuras

### Características Planificadas
- [ ] **Modo Multijugador**: Competencia en tiempo real
- [ ] **Grabación de Sesiones**: Replay de mejores actuaciones
- [ ] **Coreografías Personalizadas**: Editor de secuencias
- [ ] **Análisis de Progreso**: Estadísticas detalladas
- [ ] **Integración con Redes Sociales**: Compartir logros

### Optimizaciones Técnicas
- [ ] **Optimización de Rendimiento**: Mejor FPS en hardware limitado
- [ ] **Calibración Automática**: Ajuste automático de cámara
- [ ] **Detección Mejorada**: Algoritmos más precisos
- [ ] **Soporte Multi-cámara**: Múltiples ángulos de captura

## 🤝 Contribuciones

### Cómo Contribuir
1. **Fork** el repositorio
2. **Crea** una rama para tu feature (`git checkout -b feature/nueva-caracteristica`)
3. **Commit** tus cambios (`git commit -am 'Añadir nueva característica'`)
4. **Push** a la rama (`git push origin feature/nueva-caracteristica`)
5. **Crea** un Pull Request

### Áreas de Contribución
- 🎭 **Nuevos Estilos de Baile**
- 🎵 **Integración Musical**
- 🎨 **Mejoras Visuales**
- 🧠 **Algoritmos de ML**
- 📱 **Optimización de Rendimiento**

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👨‍💻 Autor

**EMARTINEZ1993**
- GitHub: [@EMARTINEZ1993](https://github.com/EMARTINEZ1993)
- Proyecto: Machine Learning Dance Game

## 🙏 Agradecimientos

- **MediaPipe Team**: Por la increíble biblioteca de detección de poses
- **Pygame Community**: Por el motor de juego robusto
- **OpenCV Contributors**: Por las herramientas de visión por computadora
- **Python Community**: Por el ecosistema de desarrollo

---

### 🎉 ¡Disfruta bailando y mejorando tus habilidades con tecnología de vanguardia!

**¿Tienes preguntas o sugerencias? ¡Abre un issue o contribuye al proyecto!** 🚀