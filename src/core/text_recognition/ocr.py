from numpy import ndarray
from pytesseract import pytesseract, image_to_string
from pathlib import Path
from config.settings import Settings
from core.storage.storage import Storage
from core.utils import TextValidator, ImagePreprocessor
from cv2 import imread


class OCR:
    """Procesa imágenes mediante OCR para extraer texto."""

    def __init__(self):
        """Inicializa con la configuración de la carpeta de salida."""
        self.storage = Storage()
        self.settings = Settings()
        self.image_preprocessor = ImagePreprocessor()
        pytesseract.tesseract_cmd = r'C:\Users\kevin.torrecilla\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'

    def extraer_texto(self, imagen_path: str, bbox: ndarray) -> tuple:
        """
        Extrae texto de una imagen usando OCR.

        Args:
            imagen_path: Ruta de la imagen.
            bbox: Coordenadas de la región de interés.

        Returns:
            Texto extraído o cadena vacía en caso de error.
        """
        try:
            # Validar y cargar imagen
            imagen = self._cargar_imagen(imagen_path)
            if imagen is None:
                return ()

            # Preprocesar imagen
            imagen_preprocesada, ruta_imagen_preprocesada = self.image_preprocessor.preprocess(imagen, bbox)

            # Procesar OCR con diferentes configuraciones
            text_lists = self._procesar_ocr(imagen_preprocesada)

            # Resumir resultados
            resultado = TextValidator.summarize_text_differences(*text_lists)
            self.storage.add_image(resultado, ruta_imagen_preprocesada)
            return resultado

        except Exception as e:
            print(f"❌ Error al procesar OCR en {imagen_path}: {e}")
            return ()

    def _cargar_imagen(self, imagen_path: str) -> ndarray | None:
        """
        Carga la imagen y obtiene su nombre.

        Args:
            imagen_path: Ruta de la imagen.

        Returns:
            Tupla con la imagen cargada (o None si falla) y el nombre del archivo.
        """
        path = Path(imagen_path)
        if not path.exists():
            print(f"❌ La imagen {imagen_path} no existe.")
            return None
        return imread(str(path))

    def _procesar_ocr(self, imagen: ndarray) -> tuple[list[str], list[str]]:
        """
        Procesa la imagen con diferentes configuraciones de OCR.
        Returns: Tupla con listas de palabras válidas por configuración.
        """
        text_lists: tuple[list[str], list[str]] = ([], [])
        print("  🔍 Validando contenido...")

        for i, config in enumerate(["--psm 6", "--psm 11"]):
            print(f"    ⚙️ Método extracción: {config}")
            texto = image_to_string(imagen, config=config, lang="spa").strip()
            palabras = self._validar_texto(texto)
            text_lists[i].extend(palabras)

        return text_lists

    def _validar_texto(self, texto: str) -> list[str]:
        """
        Valida el texto extraído y extrae palabras válidas.

        Args:
            texto: Texto extraído por OCR.

        Returns:
            Lista de palabras válidas.
        """
        if not TextValidator.contains_text(texto):
            print("❌ No se encontró texto válido")
            return []
        palabras = TextValidator.extract_valid_words(texto)
        if not palabras:
            print("❌ No se encontraron palabras válidas")
            return []
        print(f"    📄 Texto extraído: {texto!r}")
        print(f"    ✅ Palabras válidas: {palabras}\n")
        return palabras
