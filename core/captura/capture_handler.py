import mss
import os
import mss.tools as msst
from config.settings import Settings
from core.utils import Utilidades
from pathlib import Path

class CaptureHandler:
    """Captura y guarda áreas de la pantalla."""
    
    def __init__(self):
        """Inicializa con la carpeta de salida."""
        self.settings = Settings()
        self.output_dir = self.settings.output_dir

    def guardar_captura(self, left: int, top: int, width: int, height: int):
        """Captura y guarda el área de la pantalla como PNG."""
        try:
            os.makedirs(self.output_dir, exist_ok=True)
        except Exception as e:
            print(f"❌ Error creando la carpeta: {e}")
            return

        with mss.mss() as sct:
            monitor = {"top": top, "left": left, "width": width, "height": height}
            nombre = Utilidades.generar_nombre_captura()
            ruta_completa = Path(self.output_dir) / nombre

            img = sct.grab(monitor)
            msst.to_png(img.rgb, img.size, output=ruta_completa)

            print(f"📸 Captura guardada como {nombre} ({width}x{height} en {left},{top})\n")