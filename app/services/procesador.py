from pathlib import Path
import shutil
import time

CARPETA_PROCESADOS = Path("uploads/procesados")


class ProcesadorAlbaranes:

    def procesar(self, archivo: Path):

        print(f"📄 Procesando {archivo.name}")

        time.sleep(1)

        destino = CARPETA_PROCESADOS / archivo.name

        shutil.move(str(archivo), str(destino))

        print(f"✅ Archivo movido a {destino}")