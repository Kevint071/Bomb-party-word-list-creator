from pathlib import Path
from numpy import ndarray, array
from config.settings import Settings
from core.utils import NameGenerator
from cv2 import (cvtColor, resize, bilateralFilter, threshold, imwrite,
                 COLOR_RGB2GRAY, INTER_CUBIC, THRESH_BINARY_INV, THRESH_OTSU)


class ImagePreprocessor:
    def __init__(self):
        self.width: float = 0
        self.height: float = 0
        self.settings = Settings()
        self.output_dir = Path(self.settings.preprocessed_images_dir)

    def preprocess(self, imagen: ndarray, bbox: ndarray) -> tuple[ndarray, Path]:
        """
        Recorta y preprocesa la imagen según el bbox dado.

        :param imagen: Imagen original como ndarray.
        :param bbox: Bounding box en formato [x_min, y_min, x_max, y_max].

        :return: Imagen binarizada preprocesada.
        """
        cropped_img = self.crop_image(imagen, bbox)
        nombre_img = NameGenerator.generate_screenshot_name()

        img = cvtColor(array(cropped_img), COLOR_RGB2GRAY)
        img = resize(img, None, fx=3, fy=3, interpolation=INTER_CUBIC)
        img = bilateralFilter(img, 11, 17, 17)
        _, img = threshold(img, 0, 255, THRESH_BINARY_INV + THRESH_OTSU)

        preprocessed_image_path = self._save_preprocessed_image(img, nombre_img)

        print("\n  🖼️ Recorte de palabra optimizado y guardado")
        print(f"    📐 Tamaño: ({self.width}x{self.height})")
        print(f"    📝 Nombre: {nombre_img}")
        print(f"    🗂️ Carpeta: {Path(self.output_dir)}\n")
        return img, preprocessed_image_path

    def _save_preprocessed_image(self, img: ndarray, nombre_img: str) -> Path:
        """
        Guarda la imagen preprocesada localmente.

        :param img: Imagen preprocesada como ndarray.
        :param bbox: Bounding box usado para nombrar la imagen.
        """
        output_path = self.output_dir / nombre_img
        output_path.parent.mkdir(parents=True, exist_ok=True)

        imwrite(str(output_path), img)
        return output_path

    def crop_image(self, imagen: ndarray, bbox: ndarray) -> ndarray:
        """
        Recorta la imagen según el bbox dado y aplica padding.

        :param imagen: Imagen original como ndarray.
        :param bbox: Bounding box en formato [x_min, y_min, x_max, y_max].
        :param padding: Padding a aplicar al recorte.

        :return: Imagen recortada.
        """
        x_min, y_min, x_max, y_max = map(int, bbox[:4])
        self.height, self.width = imagen.shape[:2]
        padding = 2

        x_min_p = max(x_min - padding, 0)
        y_min_p = max(y_min - padding, 0)
        x_max_p = min(x_max + padding, self.width)
        y_max_p = min(y_max + padding, self.height)

        cropped_img = imagen[y_min_p:y_max_p, x_min_p:x_max_p]
        return cropped_img
