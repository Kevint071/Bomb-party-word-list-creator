import threading
from core.utils import Utilidades
from config.settings import Settings
from .click_handler import ClickHandler
from .screen_capture import ScreenCapture
from .mouse_handler import MouseHandler
from .keyboard_monitor import KeyboardMonitor


class CapturadorDePantalla:
    """Clase principal que orquesta la captura de pantalla."""

    def __init__(self):
        """Inicializa el capturador con coordenadas de selección vacías."""
        self.ruta: str
        self.screen_capture: ScreenCapture

    def iniciar_captura(self):
        """Inicia la captura detectando clics y cancelación con Ctrl+C."""
        self.ruta = Utilidades.seleccionar_carpeta(Settings.DEFAULT_OUTPUT_DIR)
        self.screen_capture = ScreenCapture(self.ruta)
        self.click_handler = ClickHandler(self.screen_capture)

        print("🔎 Haz clic izquierdo y arrastra para seleccionar un área...")
        print("🎈 Presiona Ctrl+C para detener el programa.\n")

        mouse_handler = MouseHandler(self.click_handler.on_click)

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
