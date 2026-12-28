"""2. Evitar que se inicie con Windows
Eso se logra eliminando el acceso directo de la carpeta de "Inicio":

Opción rápida: Eliminar manualmente
Presioná Win + R, escribí:

makefile
Copiar
Editar
shell:startup
Se abrirá la carpeta de Inicio automático de tu usuario.

Eliminá el acceso directo llamado misterioso.lnk (o como lo hayas llamado).

Opción desde Python:
"""
import os

ruta = os.path.join(
    os.environ["APPDATA"],
    "Microsoft", "Windows", "Start Menu", "Programs", "Startup",
    "Ocurrencia-misteriosa.lnk"
)

if os.path.exists(ruta):
    os.remove(ruta)
    print("¡Acceso directo eliminado!")
else:
    print("No se encontró el acceso directo.")
