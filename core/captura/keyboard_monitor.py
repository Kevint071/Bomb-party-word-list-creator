import threading
import keyboard
from .mouse_handler import MouseHandler


class KeyboardMonitor:
    """Monitorea la tecla de cancelación (Ctrl+C)."""

    def monitorear_cancelacion(self, mouse_handler: MouseHandler):
        """Monitorea la tecla de cancelación y detiene el listener del ratón."""

        hilo_cancelacion = threading.Thread(
            target=KeyboardMonitor.esperar_cancelacion,
            args=(mouse_handler,),
            daemon=True)

        hilo_cancelacion.start()

    @staticmethod
    def esperar_cancelacion(mouse_handler: MouseHandler):
        """Espera la combinación Ctrl+C y detiene el listener del ratón."""
        keyboard.wait('ctrl+c')

        if mouse_handler.is_alive():
            mouse_handler.stop()
            print("🛑 Programa detenido por el usuario.")
