from threading import Lock


class SignalManager:
    """Maneja la señal de vida de un proceso"""
    
    _instances: dict[str, 'SignalManager'] = {}
    _lock: Lock = Lock()

    def __new__(cls, name: str) -> 'SignalManager':
        """Crea o devuelve una instancia única de una señal"""

        with cls._lock:
            if name not in cls._instances:
                instance = super().__new__(cls)
                cls._instances[name] = instance

        return cls._instances[name]

    def __init__(self, name: str):
        if not hasattr(self, "_is_alive"): # También se puede hacer if not self._is_alive
            self._is_alive: bool = True

    def kill(self):
        """Marca la señal como inactiva."""
        self._is_alive = False

    @property
    def is_alive(self):
        """Verifica si la señal está activa"""
        return self._is_alive
