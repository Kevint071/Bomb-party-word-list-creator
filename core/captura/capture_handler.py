import mss
import os
import mss.tools as msst
from config.settings import Settings
from core.utils import Utilidades
from pathlib import Path
from typing import Optional
from queue import Queue


class CaptureHandler:
    """Captura y guarda áreas de la pantalla."""

    def __init__(self, capture_queue: Queue):
        """Inicializa con la carpeta de salida y una cola para los paths."""
        self.settings = Settings()
        self.images_dir = self.settings.images_dir
        self.capture_queue = capture_queue  # Cola para enviar image_path

    def guardar_captura(self, left: int, top: int, width: int, height: int) -> Optional[Path]:
        """Captura y guarda el área de la pantalla como PNG.

        Args:
            left: Coordenada x del área.
            top: Coordenada y del área.
            width: Ancho del área.
            height: Alto del área.

        Returns:
            La ruta de la imagen guardada o None si hay error.
        """
        try:
            os.makedirs(self.images_dir, exist_ok=True)
        except Exception as e:
            print(f"❌ Error creando la carpeta: {e}")
            return None

        nombre = Utilidades.generar_nombre_captura()
        ruta_completa = Path(self.images_dir) / nombre

        with mss.mss() as sct:
            monitor = {"top": top, "left": left,
                       "width": width, "height": height}
            img = sct.grab(monitor)
            msst.to_png(img.rgb, img.size, output=str(ruta_completa))

        print(
            f"📸 Captura guardada como {nombre} ({width}x{height} en {left},{top})")

        # Enviar el image_path a la cola
        self.capture_queue.put(ruta_completa)

        return ruta_completa
