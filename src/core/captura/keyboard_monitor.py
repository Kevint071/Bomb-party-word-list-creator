import keyboard
from config.signals import SignalManager


class KeyboardMonitor:
    """Monitorea la tecla de cancelación (Esc) y activa una señal de detención."""

    def __init__(self) -> None:
        self._esc_pressed: bool = False
        self.captures_signal = SignalManager("captures")

    def monitorear_cancelacion(self):
        """Registra la tecla Esc como atajo para detener la ejecución."""

        if not self._esc_pressed:
            keyboard.add_hotkey('esc', self._detener_ejecucion)
            self._esc_pressed = True

    def _detener_ejecucion(self):
        """Callback al presionar Esc."""

        print("🛑 Se ha detenido la ejecución del programa")
        self._esc_pressed = False
        self.captures_signal.kill()
        keyboard.remove_hotkey('esc')