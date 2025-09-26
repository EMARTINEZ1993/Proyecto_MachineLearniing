
import cv2
import mediapipe as mp
import numpy as np
import time
import json
import os
import pygame
import math
import random

# --------------- Configuración -------------------------------------------------
WIDTH, HEIGHT = 1400, 800
CAMERA_W, CAMERA_H = 640, 480
FPS = 30

# Configuración del juego
SONG_DURATION = 90  # duración de la canción en segundos (aumentado para más poses)

# Sistema de dificultad ajustable
DIFFICULTY_LEVELS = {
    'Principiante': {
        'bpm': 100,
        'pose_beats': 4,
        'transition_beats': 1.0,
        'tolerance': 0.85,
        'color': (100, 255, 100)
    },
    'Intermedio': {
        'bpm': 120,
        'pose_beats': 3,
        'transition_beats': 0.5,
        'tolerance': 0.75,
        'color': (255, 255, 100)
    },
    'Profesional': {
        'bpm': 140,
        'pose_beats': 2,
        'transition_beats': 0.25,
        'tolerance': 0.65,
        'color': (255, 100, 100)
    },
    'Extremo': {
        'bpm': 160,
        'pose_beats': 1.5,
        'transition_beats': 0.15,
        'tolerance': 0.55,
        'color': (255, 50, 255)
    }
}

# Configuración dinámica basada en dificultad (se actualiza en runtime)
current_difficulty = 'Profesional'
BEATS_PER_MINUTE = DIFFICULTY_LEVELS[current_difficulty]['bpm']
BEAT_INTERVAL = 60.0 / BEATS_PER_MINUTE
POSE_DURATION = BEAT_INTERVAL * DIFFICULTY_LEVELS[current_difficulty]['pose_beats']
TRANSITION_TIME = BEAT_INTERVAL * DIFFICULTY_LEVELS[current_difficulty]['transition_beats']

# Archivos
MUSIC_FILE = 'Caliente - Cheka  Official Vídeo.mp3'

# --------------- MediaPipe setup ----------------------------------------
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
POSE_CONNECTIONS = mp_pose.POSE_CONNECTIONS

# Landmark indices importantes
KEY_LANDMARKS = [
    mp_pose.PoseLandmark.LEFT_SHOULDER.value,
    mp_pose.PoseLandmark.RIGHT_SHOULDER.value,
    mp_pose.PoseLandmark.LEFT_ELBOW.value,
    mp_pose.PoseLandmark.RIGHT_ELBOW.value,
    mp_pose.PoseLandmark.LEFT_WRIST.value,
    mp_pose.PoseLandmark.RIGHT_WRIST.value,
    mp_pose.PoseLandmark.LEFT_HIP.value,
    mp_pose.PoseLandmark.RIGHT_HIP.value,
    mp_pose.PoseLandmark.LEFT_KNEE.value,
    mp_pose.PoseLandmark.RIGHT_KNEE.value,
    mp_pose.PoseLandmark.LEFT_ANKLE.value,
    mp_pose.PoseLandmark.RIGHT_ANKLE.value
]

def update_difficulty_settings(difficulty_name):
    """Actualiza los parámetros de tiempo basados en la dificultad seleccionada"""
    global current_difficulty, BEATS_PER_MINUTE, BEAT_INTERVAL, POSE_DURATION, TRANSITION_TIME
    
    if difficulty_name in DIFFICULTY_LEVELS:
        current_difficulty = difficulty_name
        settings = DIFFICULTY_LEVELS[difficulty_name]
        
        BEATS_PER_MINUTE = settings['bpm']
        BEAT_INTERVAL = 60.0 / BEATS_PER_MINUTE
        POSE_DURATION = BEAT_INTERVAL * settings['pose_beats']
        TRANSITION_TIME = BEAT_INTERVAL * settings['transition_beats']
        
        print(f"🎯 Dificultad cambiada a: {difficulty_name}")
        print(f"   BPM: {BEATS_PER_MINUTE}, Duración pose: {POSE_DURATION:.2f}s")
        return True
    return False

# --------------- Coreografía Predefinida ---------------------------------

def create_dance_styles():
    """Crea diferentes estilos de baile organizados por categorías"""
    dance_styles = {}
    
    # ESTILO HIP-HOP
    dance_styles['Hip-Hop'] = []
    
    # Hip-Hop Pose 1: Windmill Prep - Pose extrema de breakdance
    hiphop1 = {
        'name': '🌪️ Windmill Prep',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.1, 'y': 0.2},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.9, 'y': 0.1},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.15, 'y': 0.35},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.85, 'y': 0.25},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.25, 'y': 0.3},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.75, 'y': 0.25},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.3, 'y': 0.45},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.7, 'y': 0.4},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.2, 'y': 0.65},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.8, 'y': 0.6},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.1, 'y': 0.85},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.9, 'y': 0.8}
        }
    }
    
    # Hip-Hop Pose 2: Power Move Freeze - Pose acrobática extrema
    hiphop2 = {
        'name': '⚡ Power Freeze',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.05, 'y': 0.4},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.95, 'y': 0.2},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.1, 'y': 0.5},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.9, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.2, 'y': 0.45},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.8, 'y': 0.3},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.25, 'y': 0.35},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.75, 'y': 0.25},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.15, 'y': 0.15},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.85, 'y': 0.1},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.05, 'y': 0.05},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.95, 'y': 0.02}
        }
    }
    
    # Hip-Hop Pose 3: Headspin Setup - Pose extrema de breakdance
    hiphop3 = {
        'name': '🔄 Headspin Setup',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.3, 'y': 0.1},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.7, 'y': 0.1},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.35, 'y': 0.25},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.65, 'y': 0.25},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.4, 'y': 0.2},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.6, 'y': 0.2},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.35, 'y': 0.15},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.65, 'y': 0.15},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.25, 'y': 0.05},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.75, 'y': 0.05},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.15, 'y': 0.02},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.85, 'y': 0.02}
        }
    }
    
    # Hip-Hop Pose 4: Flare Extremo - Movimiento acrobático avanzado
    hiphop4 = {
        'name': '🔥 Flare Extremo',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.05, 'y': 0.3},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.95, 'y': 0.3},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.1, 'y': 0.4},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.9, 'y': 0.4},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.2, 'y': 0.35},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.8, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.15, 'y': 0.2},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.85, 'y': 0.2},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.05, 'y': 0.1},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.95, 'y': 0.1},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.02, 'y': 0.05},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.98, 'y': 0.05}
        }
    }
    
    # Hip-Hop Pose 5: Air Track Extremo - Salto acrobático
    hiphop5 = {
        'name': '🚀 Air Track Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.2, 'y': 0.05},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.8, 'y': 0.05},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.25, 'y': 0.15},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.75, 'y': 0.15},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.35, 'y': 0.1},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.65, 'y': 0.1},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.4, 'y': 0.2},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.6, 'y': 0.2},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.3, 'y': 0.4},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.7, 'y': 0.4},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.25, 'y': 0.6},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.75, 'y': 0.6}
        }
    }

    dance_styles['Hip-Hop'].extend([hiphop1, hiphop2, hiphop3, hiphop4, hiphop5])
    
    # ESTILO LATINO
    dance_styles['Latino'] = []
    
    # Latino Pose 1: Salsa Vuelta Extrema - Giro profesional con extensión
    latino1 = {
        'name': '💃 Salsa Vuelta Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.05, 'y': 0.15},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.95, 'y': 0.1},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.15, 'y': 0.25},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.85, 'y': 0.2},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.25, 'y': 0.3},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.75, 'y': 0.3},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.3, 'y': 0.55},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.7, 'y': 0.55},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.2, 'y': 0.75},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.8, 'y': 0.75},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.1, 'y': 0.9},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.9, 'y': 0.9}
        }
    }
    
    # Latino Pose 2: Bachata Sensual Pro - Movimiento avanzado de cadera
    latino2 = {
        'name': '🔥 Bachata Sensual Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.15, 'y': 0.25},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.85, 'y': 0.45},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.25, 'y': 0.4},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.75, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.35, 'y': 0.3},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.65, 'y': 0.3},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.25, 'y': 0.55},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.75, 'y': 0.65},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.2, 'y': 0.8},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.8, 'y': 0.75},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.15, 'y': 0.95},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.85, 'y': 0.9}
        }
    }
    
    # Latino Pose 3: Salsa Acrobática - Movimiento extremo con salto
    latino3 = {
        'name': '🌟 Salsa Acrobática',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.1, 'y': 0.1},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.9, 'y': 0.05},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.2, 'y': 0.2},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.8, 'y': 0.15},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.3, 'y': 0.25},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.7, 'y': 0.25},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.35, 'y': 0.4},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.65, 'y': 0.4},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.25, 'y': 0.6},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.75, 'y': 0.55},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.15, 'y': 0.8},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.85, 'y': 0.75}
        }
    }
    
    # Latino Pose 4: Tango Extremo - Pose dramática avanzada
    latino4 = {
        'name': '🎭 Tango Extremo',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.05, 'y': 0.2},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.95, 'y': 0.3},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.15, 'y': 0.35},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.85, 'y': 0.4},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.25, 'y': 0.3},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.75, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.2, 'y': 0.55},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.8, 'y': 0.6},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.1, 'y': 0.8},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.9, 'y': 0.75},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.05, 'y': 0.95},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.95, 'y': 0.9}
        }
    }

    dance_styles['Latino'].extend([latino1, latino2, latino3, latino4])
    
    # ESTILO RETRO/CLÁSICO
    dance_styles['Retro'] = []
    
    # Retro Pose 1: Disco Fever Pro - Movimiento extremo de John Travolta
    retro1 = {
        'name': '🕺 Disco Fever Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.1, 'y': 0.7},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.9, 'y': 0.05},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.2, 'y': 0.6},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.8, 'y': 0.15},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.3, 'y': 0.35},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.7, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.35, 'y': 0.55},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.65, 'y': 0.55},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.25, 'y': 0.75},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.75, 'y': 0.75},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.15, 'y': 0.9},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.85, 'y': 0.9}
        }
    }
    
    # Retro Pose 2: Moonwalk Extremo - Posición de deslizamiento profesional
    retro2 = {
        'name': '🌙 Moonwalk Extremo',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.2, 'y': 0.25},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.8, 'y': 0.25},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.25, 'y': 0.35},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.75, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.35, 'y': 0.3},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.65, 'y': 0.3},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.3, 'y': 0.55},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.7, 'y': 0.55},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.2, 'y': 0.8},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.8, 'y': 0.7},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.1, 'y': 0.95},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.9, 'y': 0.85}
        }
    }
    
    # Retro Pose 3: Thriller Zombie Pro - Movimiento dramático extremo
    retro3 = {
        'name': '🧟 Thriller Zombie Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.05, 'y': 0.2},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.95, 'y': 0.2},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.15, 'y': 0.35},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.85, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.25, 'y': 0.3},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.75, 'y': 0.3},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.3, 'y': 0.6},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.7, 'y': 0.6},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.2, 'y': 0.85},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.8, 'y': 0.85},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.1, 'y': 0.95},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.9, 'y': 0.95}
        }
    }
    
    # Retro Pose 4: Saturday Night Fever Extremo - Pose icónica avanzada
    retro4 = {
        'name': '🌟 Saturday Fever Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.1, 'y': 0.05},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.9, 'y': 0.8},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.2, 'y': 0.15},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.8, 'y': 0.7},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.3, 'y': 0.25},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.7, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.35, 'y': 0.5},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.65, 'y': 0.6},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.25, 'y': 0.7},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.75, 'y': 0.8},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.15, 'y': 0.85},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.85, 'y': 0.95}
        }
    }

    dance_styles['Retro'].extend([retro1, retro2, retro3, retro4])
    
    # ESTILO K-POP
    dance_styles['K-Pop'] = []
    
    # K-Pop Pose 1: K-Pop Finger Heart Pro - Pose icónica extrema
    kpop1 = {
        'name': '💖 K-Pop Heart Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.35, 'y': 0.15},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.65, 'y': 0.15},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.25, 'y': 0.25},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.75, 'y': 0.25},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.3, 'y': 0.35},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.7, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.35, 'y': 0.55},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.65, 'y': 0.55},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.25, 'y': 0.75},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.75, 'y': 0.75},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.15, 'y': 0.9},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.85, 'y': 0.9}
        }
    }
    
    # K-Pop Pose 2: Voguing Pro - Pose dramática extrema
    kpop2 = {
        'name': '💅 Vogue Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.05, 'y': 0.1},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.95, 'y': 0.7},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.15, 'y': 0.2},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.85, 'y': 0.6},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.25, 'y': 0.3},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.75, 'y': 0.4},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.3, 'y': 0.55},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.7, 'y': 0.65},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.2, 'y': 0.8},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.8, 'y': 0.75},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.1, 'y': 0.95},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.9, 'y': 0.9}
        }
    }
    
    # K-Pop Pose 3: K-Pop Jump Extremo - Salto coreográfico avanzado
    kpop3 = {
        'name': '🎤 K-Pop Jump Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.15, 'y': 0.05},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.85, 'y': 0.05},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.25, 'y': 0.15},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.75, 'y': 0.15},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.35, 'y': 0.2},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.65, 'y': 0.2},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.4, 'y': 0.35},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.6, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.3, 'y': 0.55},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.7, 'y': 0.55},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.25, 'y': 0.75},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.75, 'y': 0.75}
        }
    }

    dance_styles['K-Pop'].extend([kpop1, kpop2, kpop3])
    
    # ESTILO URBANO
    dance_styles['Urbano'] = []
    
    # Urbano Pose 1: B-Boy Freeze Pro - Freeze acrobático extremo
    urbano1 = {
        'name': '🕺 B-Boy Freeze Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.05, 'y': 0.6},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.95, 'y': 0.2},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.15, 'y': 0.5},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.85, 'y': 0.3},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.25, 'y': 0.35},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.75, 'y': 0.25},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.2, 'y': 0.15},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.8, 'y': 0.1},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.1, 'y': 0.05},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.9, 'y': 0.02},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.05, 'y': 0.01},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.95, 'y': 0.01}
        }
    }
    
    # Urbano Pose 2: Twerk Pro - Movimiento urbano extremo
    urbano2 = {
        'name': '🍑 Twerk Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.2, 'y': 0.8},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.8, 'y': 0.8},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.25, 'y': 0.7},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.75, 'y': 0.7},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.3, 'y': 0.45},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.7, 'y': 0.45},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.25, 'y': 0.75},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.75, 'y': 0.75},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.2, 'y': 0.9},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.8, 'y': 0.9},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.15, 'y': 0.95},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.85, 'y': 0.95}
        }
    }
    
    # Urbano Pose 3: Krump Extremo - Movimiento agresivo avanzado
    urbano3 = {
        'name': '💥 Krump Extremo',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.05, 'y': 0.05},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.95, 'y': 0.95},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.15, 'y': 0.15},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.85, 'y': 0.85},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.25, 'y': 0.25},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.75, 'y': 0.75},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.3, 'y': 0.4},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.7, 'y': 0.6},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.2, 'y': 0.65},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.8, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.1, 'y': 0.85},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.9, 'y': 0.15}
        }
    }
    
    # Urbano Pose 4: Popping Extremo - Movimiento robótico avanzado
    urbano4 = {
        'name': '🤖 Popping Extremo',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.1, 'y': 0.3},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.9, 'y': 0.1},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.2, 'y': 0.2},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.8, 'y': 0.2},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.3, 'y': 0.3},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.7, 'y': 0.3},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.35, 'y': 0.55},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.65, 'y': 0.55},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.25, 'y': 0.8},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.75, 'y': 0.8},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.15, 'y': 0.95},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.85, 'y': 0.95}
        }
    }
    
    # Urbano Pose 5: Locking Pro - Movimiento de bloqueo extremo
    urbano5 = {
        'name': '🔒 Locking Pro',
        'landmarks': {
            mp_pose.PoseLandmark.LEFT_WRIST.value: {'x': 0.05, 'y': 0.4},
            mp_pose.PoseLandmark.RIGHT_WRIST.value: {'x': 0.95, 'y': 0.15},
            mp_pose.PoseLandmark.LEFT_ELBOW.value: {'x': 0.15, 'y': 0.3},
            mp_pose.PoseLandmark.RIGHT_ELBOW.value: {'x': 0.85, 'y': 0.25},
            mp_pose.PoseLandmark.LEFT_SHOULDER.value: {'x': 0.25, 'y': 0.35},
            mp_pose.PoseLandmark.RIGHT_SHOULDER.value: {'x': 0.75, 'y': 0.35},
            mp_pose.PoseLandmark.LEFT_HIP.value: {'x': 0.3, 'y': 0.6},
            mp_pose.PoseLandmark.RIGHT_HIP.value: {'x': 0.7, 'y': 0.6},
            mp_pose.PoseLandmark.LEFT_KNEE.value: {'x': 0.2, 'y': 0.85},
            mp_pose.PoseLandmark.RIGHT_KNEE.value: {'x': 0.8, 'y': 0.85},
            mp_pose.PoseLandmark.LEFT_ANKLE.value: {'x': 0.1, 'y': 0.95},
            mp_pose.PoseLandmark.RIGHT_ANKLE.value: {'x': 0.9, 'y': 0.95}
        }
    }

    dance_styles['Urbano'].extend([urbano1, urbano2, urbano3, urbano4, urbano5])
    
    return dance_styles

# --------------- Funciones matemáticas ---------------------------------

def angle_between(a, b, c):
    a = np.array(a, dtype=np.float32)
    b = np.array(b, dtype=np.float32)
    c = np.array(c, dtype=np.float32)
    ba = a - b
    bc = c - b
    denom = (np.linalg.norm(ba) * np.linalg.norm(bc)) + 1e-8
    cos_angle = np.dot(ba, bc) / denom
    cos_angle = np.clip(cos_angle, -1.0, 1.0)
    angle = np.degrees(np.arccos(cos_angle))
    return float(angle)

def landmark_to_xy(landmark, frame_shape):
    h, w = frame_shape[:2]
    return (int(landmark.x * w), int(landmark.y * h))

def extract_key_angles(landmarks, frame_shape):
    try:
        L_SHOULDER = mp_pose.PoseLandmark.LEFT_SHOULDER.value
        R_SHOULDER = mp_pose.PoseLandmark.RIGHT_SHOULDER.value
        L_ELBOW = mp_pose.PoseLandmark.LEFT_ELBOW.value
        R_ELBOW = mp_pose.PoseLandmark.RIGHT_ELBOW.value
        L_WRIST = mp_pose.PoseLandmark.LEFT_WRIST.value
        R_WRIST = mp_pose.PoseLandmark.RIGHT_WRIST.value
        L_HIP = mp_pose.PoseLandmark.LEFT_HIP.value
        R_HIP = mp_pose.PoseLandmark.RIGHT_HIP.value
        L_KNEE = mp_pose.PoseLandmark.LEFT_KNEE.value
        R_KNEE = mp_pose.PoseLandmark.RIGHT_KNEE.value
        L_ANKLE = mp_pose.PoseLandmark.LEFT_ANKLE.value
        R_ANKLE = mp_pose.PoseLandmark.RIGHT_ANKLE.value

        def lm(i):
            return landmark_to_xy(landmarks[i], frame_shape)

        angles = {}
        angles['left_elbow'] = angle_between(lm(L_SHOULDER), lm(L_ELBOW), lm(L_WRIST))
        angles['right_elbow'] = angle_between(lm(R_SHOULDER), lm(R_ELBOW), lm(R_WRIST))
        angles['left_knee'] = angle_between(lm(L_HIP), lm(L_KNEE), lm(L_ANKLE))
        angles['right_knee'] = angle_between(lm(R_HIP), lm(R_KNEE), lm(R_ANKLE))
        angles['left_shoulder_hip'] = angle_between(lm(L_SHOULDER), lm(L_HIP), lm(L_KNEE))
        angles['right_shoulder_hip'] = angle_between(lm(R_SHOULDER), lm(R_HIP), lm(R_KNEE))
        return angles
    except Exception:
        return None

def calculate_pose_similarity(player_landmarks, target_pose):
    """Calcula la similitud entre la pose del jugador y la pose objetivo con evaluación mejorada"""
    if not player_landmarks:
        return 0.0
    
    score = 0.0
    total_points = 0
    
    # Pesos diferentes para diferentes partes del cuerpo
    landmark_weights = {
        mp_pose.PoseLandmark.LEFT_WRIST.value: 1.5,  # Brazos más importantes
        mp_pose.PoseLandmark.RIGHT_WRIST.value: 1.5,
        mp_pose.PoseLandmark.LEFT_ELBOW.value: 1.2,
        mp_pose.PoseLandmark.RIGHT_ELBOW.value: 1.2,
        mp_pose.PoseLandmark.LEFT_SHOULDER.value: 1.0,
        mp_pose.PoseLandmark.RIGHT_SHOULDER.value: 1.0,
        mp_pose.PoseLandmark.LEFT_HIP.value: 0.8,  # Caderas menos críticas
        mp_pose.PoseLandmark.RIGHT_HIP.value: 0.8,
        mp_pose.PoseLandmark.LEFT_KNEE.value: 1.0,
        mp_pose.PoseLandmark.RIGHT_KNEE.value: 1.0,
        mp_pose.PoseLandmark.LEFT_ANKLE.value: 1.3,  # Pies importantes para el ritmo
        mp_pose.PoseLandmark.RIGHT_ANKLE.value: 1.3
    }
    
    # Comparar posiciones de landmarks clave
    for landmark_id in KEY_LANDMARKS:
        if landmark_id in target_pose['landmarks']:
            player_lm = player_landmarks.landmark[landmark_id]
            target_lm = target_pose['landmarks'][landmark_id]
            
            # Calcular distancia euclidiana
            dx = player_lm.x - target_lm['x']
            dy = player_lm.y - target_lm['y']
            distance = math.sqrt(dx*dx + dy*dy)
            
            # Aplicar tolerancia basada en dificultad
            base_tolerance = DIFFICULTY_LEVELS[current_difficulty]['tolerance']
            tolerance = base_tolerance * (1.2 if 'B-Boy' in target_pose['name'] or 'Vogue' in target_pose['name'] else 1.0)
            
            # Convertir distancia a puntuación con peso
            weight = landmark_weights.get(landmark_id, 1.0)
            point_score = max(0, 100 - (distance / tolerance * 100)) * weight
            score += point_score
            total_points += 100 * weight
    
    # Bonus por mantener la pose estable
    final_score = (score / total_points * 100) if total_points > 0 else 0.0
    
    # Sistema de bonificación por precisión
    if final_score > 90:
        final_score = min(100, final_score * 1.1)  # Bonus del 10% para poses excelentes
    elif final_score > 75:
        final_score = min(100, final_score * 1.05)  # Bonus del 5% para poses buenas
    
    return final_score

# --------------- Pygame helpers -----------------------------------------

def cvframe_to_pygame(frame):
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame_rgb = cv2.resize(frame_rgb, (CAMERA_W, CAMERA_H))
    frame_rgb = np.rot90(frame_rgb)
    surf = pygame.surfarray.make_surface(frame_rgb)
    surf = pygame.transform.flip(surf, True, False)
    return surf

def draw_pose_landmarks(frame, landmarks):
    """Dibuja los puntos de pose en el frame de la cámara"""
    if landmarks is None:
        return frame
    
    h, w, _ = frame.shape
    
    # Dibujar conexiones
    for connection in POSE_CONNECTIONS:
        start_idx = connection[0]
        end_idx = connection[1]
        
        if start_idx < len(landmarks.landmark) and end_idx < len(landmarks.landmark):
            start_landmark = landmarks.landmark[start_idx]
            end_landmark = landmarks.landmark[end_idx]
            
            if start_landmark.visibility > 0.5 and end_landmark.visibility > 0.5:
                start_x = int(start_landmark.x * w)
                start_y = int(start_landmark.y * h)
                end_x = int(end_landmark.x * w)
                end_y = int(end_landmark.y * h)
                
                cv2.line(frame, (start_x, start_y), (end_x, end_y), (0, 255, 0), 2)
    
    # Dibujar puntos clave
    for idx, landmark in enumerate(landmarks.landmark):
        if landmark.visibility > 0.5:
            x = int(landmark.x * w)
            y = int(landmark.y * h)
            
            # Color diferente para puntos clave importantes
            if idx in KEY_LANDMARKS:
                cv2.circle(frame, (x, y), 6, (255, 0, 0), -1)  # Rojo para puntos clave
                cv2.circle(frame, (x, y), 8, (255, 255, 255), 2)  # Borde blanco
            else:
                cv2.circle(frame, (x, y), 4, (0, 255, 0), -1)  # Verde para otros puntos
    
    return frame

def draw_avatar(surface, target_pose, scale=1.0, offset_x=0, offset_y=0):
    """Dibuja el avatar objetivo con renderizado profesional y anatomía realista"""
    if not target_pose or 'landmarks' not in target_pose:
        return
    
    w, h = surface.get_size()
    points = {}
    
    # Convertir landmarks a coordenadas de pantalla
    for landmark_id, coords in target_pose['landmarks'].items():
        x = int(coords['x'] * w * scale) + offset_x
        y = int(coords['y'] * h * scale) + offset_y
        points[landmark_id] = (x, y)
    
    # Colores profesionales para diferentes partes del cuerpo
    colors = {
        'torso': (0, 255, 150),      # Verde neón para torso
        'arms': (255, 100, 255),     # Magenta para brazos
        'legs': (100, 200, 255),     # Azul cyan para piernas
        'joints': (255, 255, 0),     # Amarillo para articulaciones
        'hands_feet': (255, 50, 50)  # Rojo para manos y pies
    }
    
    # Definir conexiones con categorías para colores
    connections = {
        'torso': [
            (mp_pose.PoseLandmark.LEFT_SHOULDER.value, mp_pose.PoseLandmark.RIGHT_SHOULDER.value),
            (mp_pose.PoseLandmark.LEFT_SHOULDER.value, mp_pose.PoseLandmark.LEFT_HIP.value),
            (mp_pose.PoseLandmark.RIGHT_SHOULDER.value, mp_pose.PoseLandmark.RIGHT_HIP.value),
            (mp_pose.PoseLandmark.LEFT_HIP.value, mp_pose.PoseLandmark.RIGHT_HIP.value),
        ],
        'arms': [
            (mp_pose.PoseLandmark.LEFT_SHOULDER.value, mp_pose.PoseLandmark.LEFT_ELBOW.value),
            (mp_pose.PoseLandmark.LEFT_ELBOW.value, mp_pose.PoseLandmark.LEFT_WRIST.value),
            (mp_pose.PoseLandmark.RIGHT_SHOULDER.value, mp_pose.PoseLandmark.RIGHT_ELBOW.value),
            (mp_pose.PoseLandmark.RIGHT_ELBOW.value, mp_pose.PoseLandmark.RIGHT_WRIST.value),
        ],
        'legs': [
            (mp_pose.PoseLandmark.LEFT_HIP.value, mp_pose.PoseLandmark.LEFT_KNEE.value),
            (mp_pose.PoseLandmark.LEFT_KNEE.value, mp_pose.PoseLandmark.LEFT_ANKLE.value),
            (mp_pose.PoseLandmark.RIGHT_HIP.value, mp_pose.PoseLandmark.RIGHT_KNEE.value),
            (mp_pose.PoseLandmark.RIGHT_KNEE.value, mp_pose.PoseLandmark.RIGHT_ANKLE.value),
        ]
    }
    
    # Dibujar líneas con colores específicos y grosor profesional
    for category, connection_list in connections.items():
        for start_id, end_id in connection_list:
            if start_id in points and end_id in points:
                # Línea principal gruesa
                pygame.draw.line(surface, colors[category], points[start_id], points[end_id], 8)
                # Línea de brillo más delgada encima
                pygame.draw.line(surface, (255, 255, 255), points[start_id], points[end_id], 3)
    
    # Dibujar articulaciones principales (joints)
    joint_landmarks = [
        mp_pose.PoseLandmark.LEFT_SHOULDER.value,
        mp_pose.PoseLandmark.RIGHT_SHOULDER.value,
        mp_pose.PoseLandmark.LEFT_ELBOW.value,
        mp_pose.PoseLandmark.RIGHT_ELBOW.value,
        mp_pose.PoseLandmark.LEFT_HIP.value,
        mp_pose.PoseLandmark.RIGHT_HIP.value,
        mp_pose.PoseLandmark.LEFT_KNEE.value,
        mp_pose.PoseLandmark.RIGHT_KNEE.value,
    ]
    
    for landmark_id in joint_landmarks:
        if landmark_id in points:
            # Círculo principal
            pygame.draw.circle(surface, colors['joints'], points[landmark_id], 12)
            # Círculo interior más pequeño
            pygame.draw.circle(surface, (255, 255, 255), points[landmark_id], 6)
    
    # Dibujar manos y pies con estilo especial
    extremities = [
        mp_pose.PoseLandmark.LEFT_WRIST.value,
        mp_pose.PoseLandmark.RIGHT_WRIST.value,
        mp_pose.PoseLandmark.LEFT_ANKLE.value,
        mp_pose.PoseLandmark.RIGHT_ANKLE.value,
    ]
    
    for landmark_id in extremities:
        if landmark_id in points:
            # Círculo principal más grande para manos y pies
            pygame.draw.circle(surface, colors['hands_feet'], points[landmark_id], 15)
            # Círculo interior con brillo
            pygame.draw.circle(surface, (255, 255, 255), points[landmark_id], 8)
            # Punto central pequeño
            pygame.draw.circle(surface, colors['hands_feet'], points[landmark_id], 3)

def draw_score_effects(surface, score, x, y):
    """Dibuja efectos visuales avanzados basados en la puntuación"""
    font_large = pygame.font.SysFont('Arial', 42, bold=True)
    font_medium = pygame.font.SysFont('Arial', 32, bold=True)
    
    # Determinar texto y color según puntuación
    if score > 95:
        color = (255, 215, 0)  # Dorado
        text = "🔥 ¡INCREÍBLE! 🔥"
        glow_color = (255, 255, 100)
        font = font_large
    elif score > 85:
        color = (0, 255, 100)  # Verde brillante
        text = "⭐ ¡PERFECTO! ⭐"
        glow_color = (100, 255, 100)
        font = font_large
    elif score > 75:
        color = (100, 255, 255)  # Cian
        text = "🎯 ¡EXCELENTE! 🎯"
        glow_color = (100, 200, 255)
        font = font_medium
    elif score > 60:
        color = (255, 255, 100)  # Amarillo
        text = "👍 ¡BIEN! 👍"
        glow_color = (255, 255, 150)
        font = font_medium
    elif score > 40:
        color = (255, 150, 100)  # Naranja
        text = "💪 ¡SIGUE ASÍ!"
        glow_color = (255, 200, 150)
        font = font_medium
    else:
        color = (255, 100, 100)  # Rojo
        text = "🎵 ¡INTENTA!"
        glow_color = (255, 150, 150)
        font = font_medium
    
    # Efecto de brillo para puntuaciones altas
    if score > 75:
        for i in range(4):
            glow_surf = font.render(text, True, glow_color)
            surface.blit(glow_surf, (x-i*2, y-i*2))
    
    # Texto principal
    text_surf = font.render(text, True, color)
    surface.blit(text_surf, (x, y))
    
    # Barra de progreso de puntuación
    bar_width = 200
    bar_height = 8
    bar_x = x
    bar_y = y + 50
    
    # Fondo de la barra
    pygame.draw.rect(surface, (50, 50, 50), (bar_x, bar_y, bar_width, bar_height))
    
    # Barra de progreso con gradiente de color
    progress_width = int((score / 100) * bar_width)
    if score > 80:
        bar_color = (0, 255, 0)  # Verde
    elif score > 60:
        bar_color = (255, 255, 0)  # Amarillo
    else:
        bar_color = (255, 100, 100)  # Rojo
        
    pygame.draw.rect(surface, bar_color, (bar_x, bar_y, progress_width, bar_height))
    pygame.draw.rect(surface, (255, 255, 255), (bar_x, bar_y, bar_width, bar_height), 2)
    
    # Mostrar puntuación numérica
    score_text = pygame.font.SysFont('Arial', 24, bold=True).render(f"{score:.0f}%", True, (255, 255, 255))
    surface.blit(score_text, (bar_x + bar_width + 10, bar_y - 5))

# --------------- Main Game Loop ------------------------------------------

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('🎵 Just Dance - ¡Baila con el Avatar! 🕺')
    clock = pygame.time.Clock()
    
    # Fuentes
    font_large = pygame.font.SysFont('Arial', 48, bold=True)
    font_medium = pygame.font.SysFont('Arial', 32, bold=True)
    font_small = pygame.font.SysFont('Arial', 24)
    
    # Cámara
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_W)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_H)
    
    pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)
    
    # Estilos de baile
    dance_styles = create_dance_styles()
    available_styles = list(dance_styles.keys())
    current_style_index = 0
    current_style = available_styles[current_style_index]
    choreography = dance_styles[current_style]
    
    # Estado del juego
    game_state = 'menu'  # 'menu', 'style_selection', 'playing', 'paused', 'finished'
    game_start_time = None
    current_pose_index = 0
    total_score = 0
    scores_list = []
    
    # Música
    music_available = os.path.exists(MUSIC_FILE)
    if music_available:
        try:
            pygame.mixer.init()
            pygame.mixer.music.load(MUSIC_FILE)
        except Exception as e:
            print(f'No se pudo cargar música: {e}')
            music_available = False
    
    running = True
    print("🎵 Just Dance iniciado!")
    print("Controles: ESPACIO=jugar/pausar, ←→=cambiar estilo, 1-4=dificultad, R=reiniciar, Q=salir")
    print(f"🎭 Estilo inicial: {current_style}")
    print(f"🎯 Dificultad inicial: {current_difficulty}")
    print("Dificultades: 1=Principiante, 2=Intermedio, 3=Profesional, 4=Extremo")
    
    while running:
        current_time = time.time()
        
        # Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    if game_state == 'menu' or game_state == 'finished':
                        # Iniciar juego
                        game_state = 'playing'
                        game_start_time = current_time
                        current_pose_index = 0
                        total_score = 0
                        scores_list = []
                        if music_available:
                            pygame.mixer.music.play(-1)  # Loop infinito
                    elif game_state == 'playing':
                        game_state = 'paused'
                        if music_available:
                            pygame.mixer.music.pause()
                    elif game_state == 'paused':
                        game_state = 'playing'
                        if music_available:
                            pygame.mixer.music.unpause()
                elif event.key == pygame.K_r:
                    # Reiniciar
                    game_state = 'menu'
                    if music_available:
                        pygame.mixer.music.stop()
                elif event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    # Cambiar estilo de baile
                    if game_state == 'menu' or game_state == 'finished':
                        if event.key == pygame.K_LEFT:
                            current_style_index = (current_style_index - 1) % len(available_styles)
                        else:
                            current_style_index = (current_style_index + 1) % len(available_styles)
                        current_style = available_styles[current_style_index]
                        choreography = dance_styles[current_style]
                        print(f"🎭 Estilo seleccionado: {current_style}")
                elif event.key == pygame.K_1:
                    # Cambiar a dificultad Principiante
                    if game_state == 'menu' or game_state == 'finished':
                        update_difficulty_settings('Principiante')
                elif event.key == pygame.K_2:
                    # Cambiar a dificultad Intermedio
                    if game_state == 'menu' or game_state == 'finished':
                        update_difficulty_settings('Intermedio')
                elif event.key == pygame.K_3:
                    # Cambiar a dificultad Profesional
                    if game_state == 'menu' or game_state == 'finished':
                        update_difficulty_settings('Profesional')
                elif event.key == pygame.K_4:
                    # Cambiar a dificultad Extremo
                    if game_state == 'menu' or game_state == 'finished':
                        update_difficulty_settings('Extremo')
        
        # Captura de cámara
        ret, frame = cap.read()
        if not ret:
            continue
        
        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = pose.process(rgb)
        
        # Lógica del juego
        current_score = 0
        current_pose = None
        next_pose = None
        transition_progress = 0.0
        
        if game_state == 'playing' and game_start_time:
            elapsed_time = current_time - game_start_time
            current_pose_index = int(elapsed_time / POSE_DURATION) % len(choreography)
            current_pose = choreography[current_pose_index]
            
            # Calcular siguiente pose para transiciones suaves
            next_pose_index = (current_pose_index + 1) % len(choreography)
            next_pose = choreography[next_pose_index]
            
            # Calcular progreso de transición
            pose_time = elapsed_time % POSE_DURATION
            if pose_time > (POSE_DURATION - TRANSITION_TIME):
                transition_progress = (pose_time - (POSE_DURATION - TRANSITION_TIME)) / TRANSITION_TIME
            
            # Evaluar pose del jugador
            if results.pose_landmarks:
                current_score = calculate_pose_similarity(results.pose_landmarks, current_pose)
                
                # Bonus por transiciones suaves
                if transition_progress > 0 and next_pose:
                    next_score = calculate_pose_similarity(results.pose_landmarks, next_pose)
                    # Interpolación entre poses durante la transición
                    blended_score = current_score * (1 - transition_progress) + next_score * transition_progress
                    current_score = max(current_score, blended_score * 0.9)  # Pequeño bonus por transición
                
                # Guardar puntuación
                if len(scores_list) <= current_pose_index:
                    scores_list.append(current_score)
                else:
                    scores_list[current_pose_index] = max(scores_list[current_pose_index], current_score)
            
            # Verificar si terminó la canción
            if elapsed_time > SONG_DURATION:
                game_state = 'finished'
                total_score = sum(scores_list) / len(scores_list) if scores_list else 0
                if music_available:
                    pygame.mixer.music.stop()
        
        # Dibujar todo
        screen.fill((20, 20, 40))  # Fondo azul oscuro
        
        # Cámara del jugador (lado izquierdo)
        if ret:
            # Dibujar puntos de pose en el frame
            frame_with_pose = draw_pose_landmarks(frame.copy(), results.pose_landmarks)
            cam_surf = cvframe_to_pygame(frame_with_pose)
            screen.blit(cam_surf, (50, 50))
            
            # Marco de la cámara
            pygame.draw.rect(screen, (255, 255, 255), (48, 48, CAMERA_W+4, CAMERA_H+4), 3)
        
        # Avatar objetivo (lado derecho)
        avatar_surf = pygame.Surface((CAMERA_W, CAMERA_H))
        avatar_surf.fill((40, 40, 60))
        
        if current_pose:
            draw_avatar(avatar_surf, current_pose)
        
        screen.blit(avatar_surf, (WIDTH - CAMERA_W - 50, 50))
        pygame.draw.rect(screen, (255, 255, 255), (WIDTH - CAMERA_W - 52, 48, CAMERA_W+4, CAMERA_H+4), 3)
        
        # Interfaz según estado del juego
        if game_state == 'menu':
            title = font_large.render('🎵 JUST DANCE 🕺', True, (255, 255, 100))
            title_rect = title.get_rect(center=(WIDTH//2, 100))
            screen.blit(title, title_rect)
            
            # Mostrar estilo actual
            style_colors = {
                'Hip-Hop': (255, 100, 100),
                'Latino': (100, 255, 100), 
                'Retro': (100, 100, 255),
                'K-Pop': (255, 100, 255),
                'Urbano': (255, 255, 100)
            }
            style_color = style_colors.get(current_style, (255, 255, 255))
            style_text = font_large.render(f'🎭 {current_style}', True, style_color)
            style_rect = style_text.get_rect(center=(WIDTH//2, 160))
            screen.blit(style_text, style_rect)
            
            # Mostrar dificultad actual
            difficulty_color = DIFFICULTY_LEVELS[current_difficulty]['color']
            difficulty_text = font_medium.render(f'Dificultad: {current_difficulty}', True, difficulty_color)
            diff_rect = difficulty_text.get_rect(center=(WIDTH//2, 200))
            screen.blit(difficulty_text, diff_rect)
            
            # Instrucciones
            instruction1 = font_medium.render('← → Cambiar estilo de baile', True, (200, 200, 200))
            inst1_rect = instruction1.get_rect(center=(WIDTH//2, HEIGHT - 180))
            screen.blit(instruction1, inst1_rect)
            
            instruction2 = font_medium.render('1-4 Cambiar dificultad', True, (200, 200, 200))
            inst2_rect = instruction2.get_rect(center=(WIDTH//2, HEIGHT - 150))
            screen.blit(instruction2, inst2_rect)
            
            instruction3 = font_medium.render('ESPACIO para comenzar', True, (255, 255, 255))
            inst3_rect = instruction3.get_rect(center=(WIDTH//2, HEIGHT - 100))
            screen.blit(instruction3, inst3_rect)
            
            # Mostrar poses del estilo actual
            y_start = 220
            poses_title = font_medium.render(f'Poses de {current_style}:', True, (255, 255, 255))
            screen.blit(poses_title, (WIDTH//2 - 150, y_start))
            
            for i, dance_pose in enumerate(choreography):
                pose_text = font_small.render(f"{i+1}. {dance_pose['name']}", True, (200, 200, 200))
                screen.blit(pose_text, (WIDTH//2 - 100, y_start + 40 + i * 25))
        
        elif game_state == 'playing':
            # Información del estilo actual
            style_colors = {
                'Hip-Hop': (255, 100, 100),
                'Latino': (100, 255, 100), 
                'Retro': (100, 100, 255),
                'K-Pop': (255, 100, 255),
                'Urbano': (255, 255, 100)
            }
            style_color = style_colors.get(current_style, (255, 255, 255))
            style_info = font_small.render(f"Estilo: {current_style}", True, style_color)
            screen.blit(style_info, (50, 50))
            
            # Información de dificultad
            difficulty_color = DIFFICULTY_LEVELS[current_difficulty]['color']
            difficulty_info = font_small.render(f"Dificultad: {current_difficulty}", True, difficulty_color)
            screen.blit(difficulty_info, (50, 80))
            
            # Información del juego
            if current_pose:
                pose_name = font_medium.render(f"Pose: {current_pose['name']}", True, (255, 255, 100))
                screen.blit(pose_name, (50, HEIGHT - 150))
            
            # Puntuación actual
            score_text = font_medium.render(f"Puntuación: {current_score:.0f}", True, (255, 255, 255))
            screen.blit(score_text, (50, HEIGHT - 100))
            
            # Efectos de puntuación mejorados
            if current_score > 0:
                draw_score_effects(screen, current_score, WIDTH//2 - 100, HEIGHT - 200)
            
            # Información de la pose actual con efectos
            if current_pose:
                # Efecto de transición en el nombre de la pose
                pose_alpha = 255
                if transition_progress > 0.7:
                    pose_alpha = int(255 * (1 - (transition_progress - 0.7) / 0.3))
                
                pose_text = font_medium.render(f"🎯 {current_pose['name']}", True, (255, 255, 255))
                screen.blit(pose_text, (50, HEIGHT - 250))
                
                # Mostrar siguiente pose durante transición
                if transition_progress > 0.5 and next_pose:
                    next_alpha = int(255 * (transition_progress - 0.5) / 0.5)
                    next_text = font_small.render(f"Siguiente: {next_pose['name']}", True, (200, 200, 200))
                    screen.blit(next_text, (50, HEIGHT - 220))
            
            # Progreso de la canción mejorado
            if game_start_time:
                elapsed = current_time - game_start_time
                progress = min(elapsed / SONG_DURATION, 1.0)
                progress_width = int((WIDTH - 100) * progress)
                
                # Fondo de la barra con gradiente
                pygame.draw.rect(screen, (30, 30, 30), (50, HEIGHT - 70, WIDTH - 100, 25))
                
                # Barra de progreso con colores dinámicos
                if progress < 0.3:
                    bar_color = (255, 100, 100)  # Rojo al inicio
                elif progress < 0.7:
                    bar_color = (255, 255, 100)  # Amarillo en el medio
                else:
                    bar_color = (100, 255, 100)  # Verde al final
                    
                pygame.draw.rect(screen, bar_color, (50, HEIGHT - 70, progress_width, 25))
                pygame.draw.rect(screen, (255, 255, 255), (50, HEIGHT - 70, WIDTH - 100, 25), 3)
                
                # Indicador de beat
                beat_progress = (elapsed % BEAT_INTERVAL) / BEAT_INTERVAL
                beat_size = int(10 + beat_progress * 15)
                pygame.draw.circle(screen, (255, 255, 255), (WIDTH - 60, HEIGHT - 57), beat_size, 2)
                
                # Contador de poses completadas
                poses_completed = len([s for s in scores_list if s > 50])
                total_poses = len(choreography)
                completion_text = font_small.render(f"🏆 Poses: {poses_completed}/{total_poses}", True, (255, 255, 255))
                screen.blit(completion_text, (50, HEIGHT - 180))
        
        elif game_state == 'paused':
            pause_text = font_large.render('PAUSADO', True, (255, 255, 0))
            pause_rect = pause_text.get_rect(center=(WIDTH//2, HEIGHT//2))
            screen.blit(pause_text, pause_rect)
            
            continue_text = font_medium.render('Presiona ESPACIO para continuar', True, (255, 255, 255))
            cont_rect = continue_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 60))
            screen.blit(continue_text, cont_rect)
        
        elif game_state == 'finished':
            final_text = font_large.render('¡JUEGO TERMINADO!', True, (255, 255, 100))
            final_rect = final_text.get_rect(center=(WIDTH//2, HEIGHT//2 - 100))
            screen.blit(final_text, final_rect)
            
            score_final = font_medium.render(f'Puntuación Final: {total_score:.0f}', True, (255, 255, 255))
            score_rect = score_final.get_rect(center=(WIDTH//2, HEIGHT//2 - 50))
            screen.blit(score_final, score_rect)
            
            # Evaluación
            if total_score > 85:
                evaluation = "¡INCREÍBLE! 🌟"
                color = (0, 255, 0)
            elif total_score > 60:
                evaluation = "¡MUY BIEN! 👏"
                color = (255, 255, 0)
            else:
                evaluation = "¡SIGUE PRACTICANDO! 💪"
                color = (255, 100, 100)
            
            eval_text = font_medium.render(evaluation, True, color)
            eval_rect = eval_text.get_rect(center=(WIDTH//2, HEIGHT//2))
            screen.blit(eval_text, eval_rect)
            
            restart_text = font_small.render('Presiona ESPACIO para jugar de nuevo', True, (200, 200, 200))
            restart_rect = restart_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 80))
            screen.blit(restart_text, restart_rect)
        
        # Controles siempre visibles
        controls = font_small.render('ESPACIO: Jugar/Pausar | R: Reiniciar | Q: Salir', True, (150, 150, 150))
        screen.blit(controls, (10, 10))
        
        pygame.display.flip()
        clock.tick(FPS)
    
    # Limpieza
    cap.release()
    pygame.quit()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()
