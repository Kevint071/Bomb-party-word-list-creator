import numpy as np
from torch import cuda
from ultralytics import YOLO
from config.settings import Settings
from logging import getLogger, WARNING


class TextDetector:
    def __init__(self):
        self.settings = Settings()  # Obtener ruta al modelo YOLOv8n
        print(self.settings.text_detector_model)
        
        self.model = YOLO(self.settings.text_detector_model)  # Cargar el modelo desde la ruta configurada

    def detect(self, image):
        """
        Detectar las palabras de una imagen con un modelo de YOLO especial para JKLM

        Returns:
            np.array: Detecciones en formato (x_min, y_min, x_max, y_max, confidences, classes), donde:
            
                    - bboxes (x_min, y_min, x_max, y_max): Coordenadas de la caja delimitadora.
                    - confidence: Nivel de certeza de las predicciones.
                    - classes: Clases del objeto detectado.
        """

        # Eliminar logs de ultralytics en la consola
        getLogger("ultralytics").setLevel(WARNING)

        # Si hay GPU disponible para la detección de texto, usarla; de lo contrario, usar CPU
        device = 'cuda' if cuda.is_available() else 'cpu'
        results = self.model.predict(image, conf=0.65, device=device)  # Realizar detección de texto

        if results[0].boxes is None or len(results[0].boxes) == 0:
            return np.array([])

        bboxes = results[0].boxes.xyxy.cpu().numpy()  # type: ignore
        confidences = results[0].boxes.conf.cpu().numpy()  # type: ignore
        classes = results[0].boxes.cls.cpu().numpy()  # type: ignore

        # Combinar la información en un solo array (formato: x_min, y_min, x_max, y_max, confianza, clase)
        detections = np.column_stack((bboxes, confidences, classes))
        return detections
