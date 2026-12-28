import os
import shutil
import win32com.client

nombre_programa = "Ocurrencia-misteriosa"
ruta_origen = os.path.abspath(nombre_programa)
carpeta_inicio = os.path.join(os.environ["APPDATA"], "Microsoft", "Windows", "Start Menu", "Programs", "Startup")
ruta_acceso_directo = os.path.join(carpeta_inicio, "Ocurrencia-misteriosa.lnk")

shell = win32com.client.Dispatch("WScript.Shell")
acceso = shell.CreateShortCut(ruta_acceso_directo)
acceso.Targetpath = ruta_origen
acceso.WorkingDirectory = os.path.dirname(ruta_origen)
acceso.save()