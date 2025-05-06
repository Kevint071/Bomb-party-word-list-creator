import keyboard
from .mouse_handler import MouseHandler


class KeyboardMonitor:
    """Monitorea la tecla de cancelación (Ctrl+C)."""

    @staticmethod
    def monitorear_cancelacion(mouse_handler: MouseHandler):
        """Espera la combinación Ctrl+C y detiene el listener del ratón."""
        keyboard.wait('ctrl+c')
        if mouse_handler.is_alive():
            mouse_handler.stop()
            print("🛑 Programa detenido por el usuario.")
