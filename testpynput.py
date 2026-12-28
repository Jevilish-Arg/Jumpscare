import time
import os
import subprocess
import random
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

# RUTA LOCAL SIMPLE
# Obtiene la carpeta exacta donde está guardado este archivo .py
base_path = os.path.dirname(os.path.abspath(__file__))

# Si ffplay.exe está en una subcarpeta llamada 'bin' junto a tu script:
ruta_ffplay = os.path.join(base_path, "bin", "ffplay.exe")

# NOTA: Si ffplay.exe está instalado en el sistema (Variables de entorno), 
# puedes reemplazar la línea anterior por simplemente:
# ruta_ffplay = "ffplay"

def reproducir_video(nombre_video):
    ruta_video = os.path.join(base_path, nombre_video)
    
    # Comprobación de seguridad para desarrollo
    if not os.path.exists(ruta_video):
        print(f"Error: El archivo de vídeo '{ruta_video}' no existe.")
        return

    print(f"Ejecutando: {ruta_ffplay} -autoexit -fs {ruta_video}")
    subprocess.run([ruta_ffplay, "-autoexit", "-fs", ruta_video])

def contar_clics():
    global contador_clics
    contador_clics += 1
    print(f"Clics acumulados: {contador_clics}/10")
    
    if contador_clics >= 10:
        contador_clics = 0
        video_azar = random.choice(list(videos.values()))
        print(f"¡10 clics! Reproduciendo: {video_azar}")
        reproducir_video(video_azar)

# Registrar escuchador
mouse.on_click(contar_clics)

print("Modo de prueba activo. Haz 10 clics en cualquier parte de la pantalla...")

while True:
    time.sleep(1)