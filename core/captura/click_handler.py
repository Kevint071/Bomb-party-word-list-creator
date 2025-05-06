# click_handler.py

from typing import Optional, Tuple
from pynput.mouse import Button
from .area_selector import AreaSelector
from .capture_handler import CaptureHandler


class ClickHandler:
    """Maneja la lógica de selección y captura de pantalla a través de clics."""

    def __init__(self, capture_handler: CaptureHandler):
        """Inicializa con herramientas para seleccionar y capturar un área.

        Args:
            area_selector: Instancia para validar y calcular áreas.
            capture_handler: Instancia para capturar el área seleccionada.
        """
        self.area_selector = AreaSelector()
        self.capture_handler = capture_handler
        self.inicio_click: Optional[Tuple[int, int]] = None
        self.fin_click: Optional[Tuple[int, int]] = None

    def on_click(self, x: int, y: int, button: Button, pressed: bool):
        """Maneja eventos de clic para registrar selección y capturar área."""
        if button != Button.left:
            return

        if pressed:
            self._marcar_inicio_click(x, y)
        else:
            self._marcar_fin_click(x, y)

            if self.inicio_click is None or self.fin_click is None:
                print("⚠️ Puntos de inicio o fin de click inválidos.")
                return

            if self.area_selector.validar_area(*self.inicio_click, *self.fin_click):
                self.capture_handler.guardar_captura(
                    *self.area_selector.calcular_area(
                        *self.inicio_click, *self.fin_click
                    )
                )

    def _marcar_inicio_click(self, x: int, y: int):
        """Registra coordenadas al presionar un clic."""
        self.inicio_click = (x, y)
        print(f"✅ Comienzo de selección en {self.inicio_click}")

    def _marcar_fin_click(self, x: int, y: int):
        """Registra coordenadas al levantar el clic."""
        self.fin_click = (x, y)
        print(f"✅ Fin de selección en {self.fin_click}")
