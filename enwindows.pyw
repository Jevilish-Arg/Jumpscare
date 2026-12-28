import os
import win32com.client

carpeta = os.path.dirname(os.path.abspath(__file__))
ruta_origen = os.path.join(carpeta, "Ocurrencia-misteriosa.pyw")

carpeta_inicio = os.path.join(os.environ["APPDATA"], "Microsoft", "Windows", "Start Menu", "Programs", "Startup")
ruta_acceso_directo = os.path.join(carpeta_inicio, "Ocurrencia-misteriosa.lnk")

shell = win32com.client.Dispatch("WScript.Shell")
acceso = shell.CreateShortCut(ruta_acceso_directo)
acceso.Targetpath = ruta_origen
acceso.WorkingDirectory = carpeta
acceso.save()