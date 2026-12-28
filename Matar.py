"""
Eliminar manualmente
Win + R:
-makefile
-Copiar
-Editar
-shell:startup
Se abrirá la carpeta de Inicio automático de tu usuario.

Eliminar el acceso directo misterioso.lnk (o como se llame).

Desde Python:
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
