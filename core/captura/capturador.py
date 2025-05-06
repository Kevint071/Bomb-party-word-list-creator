from typing import Optional, Tuple
from pynput.mouse import Button
import threading
from core.utils import Utilidades
from config.settings import Settings
from .area_selector import AreaSelector
from .screen_capture import ScreenCapture
from .mouse_handler import MouseHandler
from .keyboard_monitor import KeyboardMonitor


class CapturadorDePantalla:
    """Clase principal que orquesta la captura de pantalla."""

    def __init__(self):
        """Inicializa el capturador con coordenadas de selección vacías."""
        self.inicio_click: Optional[Tuple[int, int]] = None
        self.fin_click: Optional[Tuple[int, int]] = None
        self.ruta: str
        self.screen_capture: ScreenCapture
        self.area_selector = AreaSelector()

    def iniciar_captura(self):
        """Inicia la captura detectando clics y cancelación con Ctrl+C."""
        self.ruta = Utilidades.seleccionar_carpeta(Settings.DEFAULT_OUTPUT_DIR)
        self.screen_capture = ScreenCapture(self.ruta)

        print("🔎 Haz clic izquierdo y arrastra para seleccionar un área...")
        print("🎈 Presiona Ctrl+C para detener el programa.\n")

        mouse_handler = MouseHandler(self.on_click)

        try:
            mouse_handler.start()
            hilo_cancelacion = threading.Thread(
                target=KeyboardMonitor.monitorear_cancelacion, args=(mouse_handler,), daemon=True)
            hilo_cancelacion.start()
            mouse_handler.join()

        except Exception as e:
            print(f"⚠️ Error con el listener del mouse: {e}")
        finally:
            if mouse_handler.is_alive():
                mouse_handler.stop()
                print("🛑 Listener detenido correctamente.")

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
                self.screen_capture.capturar_area(*self.area_selector.calcular_area(
                    *self.inicio_click, *self.fin_click))

    def _marcar_inicio_click(self, x: int, y: int):
        """Registra coordenadas al presionar un clic."""
        self.inicio_click = (x, y)
        print(f"✅ Comienzo de selección en {self.inicio_click}")

    def _marcar_fin_click(self, x: int, y: int):
        """Registra coordenadas al levantar el clic presionado."""
        self.fin_click = (x, y)
        print(f"✅ Fin de selección en {self.fin_click}")
