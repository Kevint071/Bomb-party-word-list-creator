from queue import Queue
from threading import Lock


class QueueManager:
    _instances: dict[str, 'QueueManager'] = {}
    _lock: Lock = Lock()
    _queue: Queue

    def __new__(cls, name: str) -> 'QueueManager':
        """Crea o devuelve una instancia única de la queue para cada nombre dado."""

        with cls._lock:
            if name not in cls._instances:
                instance = super().__new__(cls)
                instance._queue = Queue()  # Se crea el atributo que almacena la queue única

                cls._instances[name] = instance
        return cls._instances[name]

    @property
    def queue(self):
        """Devuelve la queue única de la instancia."""
        return self._queue  # Se devuelve la queue única, que fue creada en el __new__
