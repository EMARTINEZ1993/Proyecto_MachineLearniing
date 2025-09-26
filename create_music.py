import numpy as np
import wave
import struct

def create_dance_music(filename='song.wav', duration=60, sample_rate=44100):
    """
    Crea una canción de baile sintética de 60 segundos a 120 BPM
    """
    # Parámetros de la música
    bpm = 120
    beat_duration = 60.0 / bpm  # 0.5 segundos por beat
    
    # Crear array de tiempo
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    
    # Frecuencias base para acordes
    frequencies = {
        'C': 261.63,
        'D': 293.66,
        'E': 329.63,
        'F': 349.23,
        'G': 392.00,
        'A': 440.00,
        'B': 493.88
    }
    
    # Progresión de acordes (C-G-Am-F)
    chord_progression = ['C', 'G', 'A', 'F']
    
    # Inicializar audio
    audio = np.zeros_like(t)
    
    # Generar música
    for i, time_point in enumerate(t):
        # Determinar qué acorde tocar basado en el tiempo
        beat_number = int(time_point / beat_duration)
        chord_index = (beat_number // 4) % len(chord_progression)
        base_freq = frequencies[chord_progression[chord_index]]
        
        # Crear acorde (fundamental + tercera + quinta)
        fundamental = base_freq
        third = base_freq * 1.25  # Tercera mayor
        fifth = base_freq * 1.5   # Quinta perfecta
        
        # Generar ondas sinusoidales para el acorde
        wave1 = 0.3 * np.sin(2 * np.pi * fundamental * time_point)
        wave2 = 0.2 * np.sin(2 * np.pi * third * time_point)
        wave3 = 0.2 * np.sin(2 * np.pi * fifth * time_point)
        
        # Agregar ritmo de batería (kick en beats 1 y 3)
        beat_in_measure = (beat_number % 4)
        if beat_in_measure in [0, 2]:  # Kick en beats 1 y 3
            kick_freq = 60
            kick_envelope = np.exp(-10 * (time_point % beat_duration))
            kick = 0.4 * kick_envelope * np.sin(2 * np.pi * kick_freq * time_point)
            audio[i] += kick
        
        # Hi-hat en todos los beats
        hihat_freq = 8000
        hihat_envelope = np.exp(-20 * (time_point % (beat_duration/2)))
        hihat = 0.1 * hihat_envelope * np.random.normal(0, 0.1)
        
        # Combinar todo
        audio[i] += wave1 + wave2 + wave3 + hihat
    
    # Normalizar audio
    audio = audio / np.max(np.abs(audio)) * 0.8
    
    # Convertir a 16-bit
    audio_16bit = (audio * 32767).astype(np.int16)
    
    # Guardar como archivo WAV
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 16-bit
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(audio_16bit.tobytes())
    
    print(f"Música creada: {filename}")
    print(f"Duración: {duration} segundos")
    print(f"BPM: {bpm}")

if __name__ == "__main__":
    create_dance_music()