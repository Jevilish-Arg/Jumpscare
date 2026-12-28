import random
import time
import os
import subprocess
import sys
import mouse

# DICCIONARIO DE VIDEOS
videos = {
    1: "uno.mp4",
    2: "dos.mp4",
    3: "tres.mp4",
    4: "cuatro.mp4",
    5: "cinco.mp4"
}

# CONFIGURACIÓN
contador_clics = 0
indice_video = 1

# RUTA BASE (compatible con PyInstaller)
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS  # ejecutable de PyInstaller
else:
    base_path = os.path.dirname(__file__)  # script normal

ruta_ffplay = os.path.join(base_path, "bin", "ffplay.exe")

def reproducir_video(nombre_video):
    ruta_video = os.path.join(base_path, nombre_video)
    # Ejecuta ffplay en pantalla completa (-fs) y se cierra al finalizar (-autoexit)
    subprocess.run([ruta_ffplay, "-autoexit", "-fs", ruta_video])

def contar_clics():
    global contador_clics, indice_video
    contador_clics += 1
    
    if contador_clics >= 10000:
        contador_clics = 0
        video_actual = videos[indice_video]
        
        reproducir_video(video_actual)
        
        # Rotación opcional al siguiente video (1 -> 2 -> 3 -> 4 -> 5 -> 1)
        indice_video = (indice_video % len(videos)) + 1

# 1. Registrar el escuchador de clics UNA SOLA VEZ
mouse.on_click(contar_clics)

# 2. Mantener el hilo principal con vida sin consumir recursos excesivos
while True:
    time.sleep(1)