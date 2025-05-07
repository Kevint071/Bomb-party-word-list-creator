import threading
from config.settings import Settings
from pynput.mouse import Listener
from .keyboard_monitor import KeyboardMonitor
from .capture_handler import CaptureHandler
from .click_handler import ClickHandler
from .stop_signal import StopSignal
from queue import Queue


class CapturadorDePantalla:
    """Clase principal que orquesta la captura de pantalla."""

    def __init__(self, capture_queue: Queue, stop_signal: StopSignal):
        self.settings = Settings()
        self.stop_signal = stop_signal
        self.keyboard_monitor = KeyboardMonitor()
        self.capture_handler = CaptureHandler(capture_queue=capture_queue)
        self.click_handler = ClickHandler(capture_handler=self.capture_handler)
        self.listener = Listener(on_click=self.click_handler.on_click)
        self.running = False

    def iniciar_captura(self):
        """Inicia la captura detectando clics y cancelación con Ctrl+C."""
        self.running = True

        print("🔎 Haz clic izquierdo y arrastra para seleccionar un área...")
        print("🎈 Presiona Ctrl+C para detener el programa.\n")

        try:
            self.iniciar_listener_mouse()
            self.iniciar_monitor_teclado()
            self.mantener_captura_activa()
        except Exception as e:
            print(f"⚠️ Error inesperado: {e}")
        finally:
            self.detener_listener_mouse()

    def iniciar_listener_mouse(self):
        """Inicia el listener del mouse en un hilo independiente."""
        mouse_thread = threading.Thread(
            target=self.listener.start, daemon=True)
        mouse_thread.start()

    def iniciar_monitor_teclado(self):
        """Inicia el monitor del teclado en un hilo separado."""
        self.keyboard_monitor.monitorear_cancelacion(self.stop_signal)

    def mantener_captura_activa(self):
        """Mantiene el programa activo hasta que se solicite detener."""
        while self.running and not self.stop_signal.is_stopped() and self.listener.running:
            threading.Event().wait(0.1)

    def detener_listener_mouse(self):
        """Detiene el listener del mouse si está activo."""
        if self.listener.running:
            self.listener.stop()

    def detener_capturas(self):
        """Detiene la captura manualmente."""
        self.running = False
        self.detener_listener_mouse()
