from config.settings import Settings
from .click_handler import ClickHandler
from .capture_handler import CaptureHandler
from .mouse_handler import MouseHandler
from .keyboard_monitor import KeyboardMonitor


class CapturadorDePantalla:
    """Clase principal que orquesta la captura de pantalla."""

    def __init__(self):
        self.settings = Settings()
        self.keyboard_monitor = KeyboardMonitor()

        self.capture_handler = CaptureHandler()
        self.click_handler = ClickHandler(self.capture_handler)
        self.mouse_handler = MouseHandler(self.click_handler.on_click)

    def iniciar_captura(self):
        """Inicia la captura detectando clics y cancelación con Ctrl+C."""
        self.ruta = self.settings.output_dir

        print("🔎 Haz clic izquierdo y arrastra para seleccionar un área...")
        print("🎈 Presiona Ctrl+C para detener el programa.\n")

        try:
            self.mouse_handler.start()
            self.keyboard_monitor.monitorear_cancelacion(self.mouse_handler)
            self.mouse_handler.join()

        except Exception as e:
            print(f"⚠️ Error inesperado: {e}")
        finally:
            if self.mouse_handler.is_alive():
                self.mouse_handler.stop()
                print("🛑 Listener detenido correctamente.")
