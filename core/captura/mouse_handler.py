from pynput.mouse import Listener, Button
from typing import Callable

class MouseHandler:
    """Maneja eventos del ratón para capturar coordenadas de selección."""
    
    def __init__(self, on_click_callback: Callable[[int, int, Button, bool], None]):
        """Inicializa con una función callback para manejar clics.
        
        Args:
            on_click_callback: Función que maneja los eventos de clic.
        """
        self.listener = Listener(on_click=on_click_callback)

    def start(self):
        """Inicia el listener del ratón."""
        self.listener.start()

    def join(self):
        """Espera a que el listener termine."""
        self.listener.join()

    def stop(self):
        """Detiene el listener del ratón."""
        self.listener.stop()

    def is_alive(self):
        """Verifica si el listener está activo."""
        return self.listener.running