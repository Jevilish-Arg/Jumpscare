import random
import time
import os
from threading import Thread
import subprocess
import sys

# CONFIGURACIÓN
probabilidad = 0.01  # 100% para test
intervalo = 5       # segundos entre chequeos

# RUTA BASE (compatible con PyInstaller)
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS  # cuando es ejecutable
else:
    base_path = os.path.dirname(__file__)  # en modo script

ruta_video = os.path.join(base_path, "Fnaf Jumpscare Sound Effect.mp4")
ruta_ffplay = os.path.join(base_path, "bin", "ffplay.exe")

def reproducir_video():
    subprocess.run([ruta_ffplay, "-autoexit", "-fs", ruta_video])

def bucle():
    while True:
        if random.random() < probabilidad:
            reproducir_video()
        time.sleep(intervalo)

Thread(target=bucle, daemon=True).start()

while True:
    time.sleep(5)
