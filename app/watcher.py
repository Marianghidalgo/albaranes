from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time
from pathlib import Path

CARPETA = Path("uploads/entrada")


class AlbaranHandler(FileSystemEventHandler):

    def on_created(self, event):

        if event.is_directory:
            return

        if event.src_path.lower().endswith(".pdf"):

            print(f"📄 Nuevo albarán: {event.src_path}")


observer = Observer()

observer.schedule(
    AlbaranHandler(),
    str(CARPETA),
    recursive=False
)

observer.start()

print("👀 Vigilando carpeta...")

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    observer.stop()

observer.join()
