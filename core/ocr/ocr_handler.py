from pathlib import Path
from typing import Optional
import pytesseract
from PIL import Image
from config.settings import Settings
from core.utils import Utilidades


class OcrHandler:
    """Procesa imágenes mediante OCR para extraer texto."""
    
    def __init__(self):
        """Inicializa con la configuración de la carpeta de salida."""
        self.settings = Settings()
        self.utilidades = Utilidades()
        self.output_dir = self.settings.output_dir
        pytesseract.pytesseract.tesseract_cmd = r'C:\Users\kevin.torrecilla\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'

    def extraer_texto(self, imagen_path: Path) -> str:
        """Extrae texto de una imagen usando OCR.

        Args:
            imagen_path: Ruta de la imagen a procesar.

        Returns:
            El texto extraído o None si no se detecta texto o hay un error.
        """
        try:
            # Verificar que la imagen exista
            if not imagen_path.exists():
                print(f"❌ La imagen {imagen_path} no existe.")
                return ""

            # Abrir la imagen con PIL
            imagen = Image.open(imagen_path)

            # Configuración para OCR optimizado (modo para texto simple)
            config = "--psm 3"  # Asume un bloque de texto uniforme
            texto = pytesseract.image_to_string(imagen, config=config, lang="spa").strip()

            # Validar si se extrajo texto
            if self.utilidades.contiene_texto(texto):
                print(f"✅ Texto extraído de {imagen_path}\n")
            return texto

        except Exception as e:
            print(f"❌ Error al procesar OCR en {imagen_path}: {e}")
            return ""
    
   