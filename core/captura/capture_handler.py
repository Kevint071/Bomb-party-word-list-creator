import mss
import os
import mss.tools as msst
from config.settings import Settings
from core.ocr.ocr_handler import OcrHandler
from core.utils import Utilidades
from pathlib import Path
from typing import Tuple, Optional


class CaptureHandler:
    """Captura y guarda áreas de la pantalla, procesa OCR para extraer texto."""

    def __init__(self):
        """Inicializa con la carpeta de salida y el manejador de OCR."""
        self.settings = Settings()
        self.output_dir = self.settings.output_dir
        self.ocr_handler = OcrHandler()

    def guardar_captura(self, left: int, top: int, width: int, height: int) -> Tuple[Optional[Path], Optional[str]]:
        """Captura y guarda el área de la pantalla como PNG, extrae texto con OCR.

        Args:
            left: Coordenada x del área.
            top: Coordenada y del área.
            width: Ancho del área.
            height: Alto del área.

        Returns:
            Una tupla con la ruta de la imagen guardada y el texto extraído (o None si hay error).
        """
        try:
            os.makedirs(self.output_dir, exist_ok=True)
        except Exception as e:
            print(f"❌ Error creando la carpeta: {e}")
            return None, None

        nombre = Utilidades.generar_nombre_captura()
        ruta_completa = Path(self.output_dir) / nombre

        with mss.mss() as sct:
            monitor = {"top": top, "left": left,
                       "width": width, "height": height}
            img = sct.grab(monitor)
            msst.to_png(img.rgb, img.size, output=ruta_completa)

        print(
            f"📸 Captura guardada como {nombre} ({width}x{height} en {left},{top})")

        # Procesar OCR
        texto = self.ocr_handler.extraer_texto(ruta_completa)
        return ruta_completa, texto
