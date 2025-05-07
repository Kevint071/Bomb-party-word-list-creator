import threading
import keyboard
from .stop_signal import StopSignal


class KeyboardMonitor:
    """Monitorea la tecla de cancelación (Ctrl+C)."""

    def monitorear_cancelacion(self, stop_signal: StopSignal):
        """Monitorea la tecla de cancelación y marca la señal de detención."""
        hilo_cancelacion = threading.Thread(
            target=KeyboardMonitor.esperar_cancelacion,
            args=(stop_signal,),
            daemon=True
        )
        hilo_cancelacion.start()

    @staticmethod
    def esperar_cancelacion(stop_signal: StopSignal):
        """Espera la combinación Ctrl+C y marca la señal de detención."""
        keyboard.wait('ctrl+c')
        stop_signal.stop()
        print("🛑 Programa detenido por el usuario.")
