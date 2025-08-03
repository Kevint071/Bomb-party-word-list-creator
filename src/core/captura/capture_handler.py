from mss import mss
from os import makedirs
from pathlib import Path
from mss.tools import to_png
from config import Settings, QueueManager
from core.utils import NameGenerator


class CaptureHandler:
    """Captura y guarda áreas de la pantalla."""

    def __init__(self):
        """Inicializa con la carpeta de salida y una cola para los paths."""
        self.settings = Settings()
        self.images_dir = self.settings.images_dir
        self.capture_queue = QueueManager("captures").queue  # Cola que almacena rutas de las imagenes

    def guardar_captura(self, left: int, top: int, width: int, height: int) -> None:
        """Captura y guarda el área de la pantalla como PNG.

        Args:
            left: Coordenada x del área.
            top: Coordenada y del área.
            width: Ancho del área.
            height: Alto del área.
        """
        try:
            makedirs(self.images_dir, exist_ok=True)
        except Exception as e:
            print(f"❌ Error creando la carpeta: {e}")
            return None

        nombre = NameGenerator.generate_screenshot_name()
        ruta_completa = str(Path(self.images_dir) / nombre)

        with mss() as sct:
            monitor = {"top": top, "left": left, "width": width, "height": height}

            img = sct.grab(monitor)
            to_png(img.rgb, img.size, output=str(ruta_completa))

        print("\n  🖼️ Captura guardada")
        print(f"    📐 Tamaño: ({width}x{height})")
        print(f"    📝 Nombre: {nombre}")
        print(f"    🗂️ Carpeta: {Path(self.images_dir)}")

        # Enviar la ruta de la imagen capturada a la cola
        self.capture_queue.put(ruta_completa)
