import threading
from config import Settings, SignalManager
from pynput.mouse import Listener
from .keyboard_monitor import KeyboardMonitor
from .capture_handler import CaptureHandler
from .click_handler import ClickHandler


class CapturadorDePantalla:
    """Clase principal que orquesta la captura de pantalla."""

    def __init__(self):
        self.settings = Settings()
        self.captures_signal = SignalManager("captures")
        self.keyboard_monitor = KeyboardMonitor()
        self.capture_handler = CaptureHandler()
        self.click_handler = ClickHandler()
        self.listener = Listener(on_click=self.click_handler.on_click)
        self.running: bool = False

    def iniciar_captura(self):
        """Inicia la captura detectando clics y cancelación con Esc."""
        self.running = True

        print("ℹ️ Haz clic izquierdo y arrastra para seleccionar un área...")
        print("🔴 Presiona Esc para detener el programa.\n")

        try:
            self.iniciar_listener_mouse()
            self.iniciar_monitor_teclado()
            self.mantener_hilo_activo()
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
        self.keyboard_monitor.monitorear_cancelacion()

    def mantener_hilo_activo(self):
        """Mantiene el hilo vivo mientras la captura esté activa."""
        while self.running and self.captures_signal.is_alive and self.listener.running:
            threading.Event().wait(0.1)

    def detener_listener_mouse(self):
        """Detiene el listener del mouse si está activo."""
        if self.listener.running:
            self.listener.stop()

    def detener_capturas(self):
        """Detiene la captura manualmente."""
        self.running = False
        self.detener_listener_mouse()
