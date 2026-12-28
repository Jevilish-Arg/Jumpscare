# Jumpscare

Broma para Windows hecha en Python. El programa queda en segundo plano, cuenta los clics del mouse y, al llegar a 10.000, reproduce un video a pantalla completa. Es un proyecto personal de aprendizaje.

**Usalo solo en tu PC o con el permiso de quien la usa.** Un susto puede caer muy mal, y los videos pueden tener sonido fuerte e imágenes bruscas.

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `Ocurrencia-misteriosa.pyw` | Programa principal. Cada 10.000 clics reproduce el siguiente video, del 1 al 5, y vuelve a empezar. La extensión `.pyw` hace que corra sin ventana de consola. |
| `testpynput.py` | Versión de prueba. Reproduce un video al azar cada 10 clics y muestra la cuenta en la consola. Usa la librería `mouse`, a pesar de su nombre. |
| `enwindows.py` | Crea un acceso directo en la carpeta de Inicio para que el programa principal arranque con Windows. |
| `Matar.py` | Borra ese acceso directo. No cierra el programa si ya está abierto. |
| `prueba.pyw` | Experimento anterior. En lugar de contar clics, cada 5 segundos tiene un 1 % de probabilidad de reproducir un video. |
| `prueba.spec` | Configuración de PyInstaller para convertir `prueba.pyw` en un `.exe`. |
| `bin/` | Herramientas de FFmpeg. El código solo usa `ffplay.exe`. |

## Requisitos

- Windows y Python 3.
- Las librerías `mouse` y `pywin32`: `pip install mouse pywin32`
- `ffplay.exe` dentro de la carpeta `bin/`.
- Los videos, que no están incluidos: `uno.mp4`, `dos.mp4`, `tres.mp4`, `cuatro.mp4` y `cinco.mp4`, junto a los programas.

## Cómo usarlo

1. Probá que funcione con `python testpynput.py` y hacé 10 clics. Para salir, `Ctrl + C` en la consola.
2. Abrí `Ocurrencia-misteriosa.pyw`.
3. Opcional: ejecutá `python enwindows.py` para que arranque con Windows.

## Cómo desactivarlo

1. Ejecutá `python Matar.py`, o presioná `Win + R`, escribí `shell:startup` y borrá el acceso directo `Ocurrencia-misteriosa`.
2. Para cerrarlo en el momento, abrí el Administrador de tareas y finalizá el proceso `pythonw.exe`. Esto también cierra otros programas de Python que corran sin consola.

## Qué practiqué

Eventos del mouse, rutas de archivos, ejecución de programas externos con `subprocess`, inicio automático en Windows y empaquetado con PyInstaller.
