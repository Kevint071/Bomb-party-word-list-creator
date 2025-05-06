from pynput.mouse import Listener

from core.captura.click_handler import ClickHandler

class MouseHandler:
    """Maneja eventos del ratón para capturar coordenadas de selección."""
    
    def __init__(self):
        """Inicializa con una función callback para manejar clics.
        
        Args:
            on_click_callback: Función que maneja los eventos de clic.
        """
        self.click_handler = ClickHandler()
        self.listener = Listener(on_click=self.click_handler.on_click)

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