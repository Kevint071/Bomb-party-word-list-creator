from pynput.mouse import Button
from core.utils import TerminalUI
from typing import Optional, Tuple
from .area_handler import AreaHandler
from .capture_handler import CaptureHandler


class ClickHandler:
    """Maneja la lógica de selección y captura de pantalla a través de clics."""

    def __init__(self):
        """Inicializa con herramientas para seleccionar y capturar un área.

        Args:
            area_handler: Instancia para validar y calcular áreas.
            capture_handler: Instancia para capturar el área seleccionada.
        """
        self.terminal_ui = TerminalUI()
        self.area_handler = AreaHandler()
        self.capture_handler = CaptureHandler()
        self.inicio_click: Optional[Tuple[int, int]] = None
        self.fin_click: Optional[Tuple[int, int]] = None

    def _obtener_area_valida(self) -> Optional[Tuple[int, int, int, int]]:
        """Devuelve las coordenadas y dimensiones del área seleccionada."""
        if self.inicio_click is None or self.fin_click is None:
            print("⚠️ Puntos de inicio o fin de click inválidos.")
            return

        if not self.area_handler.validar_area(*self.inicio_click, *self.fin_click):
            return

        return self.area_handler.calcular_area(*self.inicio_click, *self.fin_click)

    def on_click(self, x: int, y: int, button: Button, pressed: bool):
        """Maneja eventos de clic para registrar selección y capturar área."""
        if button != Button.left:
            return

        if pressed:
            self.terminal_ui.print_horizontal_line()
            print("\n📍 SELECCION DETECTADA")
            self._marcar_inicio_click(x, y)
        else:
            self._marcar_fin_click(x, y)

            if (area := self._obtener_area_valida()) is None:
                return

            self.capture_handler.guardar_captura(*area)

    def _marcar_inicio_click(self, x: int, y: int):
        """Registra coordenadas al presionar un clic."""
        self.inicio_click = (x, y)
        print(f"  🟢 Inicio: {str(self.inicio_click):<15}")

    def _marcar_fin_click(self, x: int, y: int):
        """Registra coordenadas al levantar el clic."""
        self.fin_click = (x, y)
        print(f"  🔴 Fin:    {str(self.fin_click):<15}")
