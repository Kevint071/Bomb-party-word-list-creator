class StopSignal:
    """Maneja la señal de detención del programa."""

    def __init__(self):
        self._stopped = False

    def stop(self):
        """Marca el programa como detenido."""
        self._stopped = True

    def is_stopped(self):
        """Verifica si el programa está detenido."""
        return self._stopped