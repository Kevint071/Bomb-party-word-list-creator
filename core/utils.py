from datetime import datetime
from tkinter import Tk, filedialog
import os

from config.settings import Settings

class Utilidades:

    def __init__(self):
        self.settings = Settings()
        self.images_dir = self.settings.images_dir

    @staticmethod
    def generar_nombre_captura() -> str:
        ahora = datetime.now()
        decima_segundo = int(ahora.microsecond / 100000)

        nombre = f"captura_{ahora.year}{ahora.month:02d}{ahora.day:02d}{ahora.hour:02d}{ahora.minute:02d}{ahora.second:02d}{decima_segundo}.png"
        return nombre

    def seleccionar_carpeta(self):
        """Muestra un diálogo para seleccionar la carpeta de guardado.

        Params:
            default_dir: Ruta de la carpeta predeterminada para el diálogo.

        Returns:
            str: Ruta de la carpeta seleccionada o default_dir si se cancela.
        """
        root = Tk()
        root.withdraw()  # Oculta la ventana principal de Tkinter

        print("📂 Selecciona la carpeta donde guardar las capturas...")

        carpeta = filedialog.askdirectory(initialdir=self.images_dir, title="Seleccionar carpeta para capturas")
        root.destroy()

        if not carpeta:
            print(f"🛑 No se seleccionó ninguna carpeta. Usando ruta {self.images_dir}\n")
            return
        
        if not os.path.isdir(carpeta):
            print("❌ La ruta seleccionada no es una carpeta válida.")
            return
        
        self.settings.images_dir = carpeta
        print(f"✅ Carpeta seleccionada: {carpeta}\n")
    
    def contiene_texto(self, texto: str) -> bool:
        """Valida si el texto extraído es significativo.

        Args:
            texto: Texto extraído de la imagen.

        Returns:
            True si el texto es válido, False de lo contrario.
        """
        print(f"🔍 Validando contenido...")
        validacion_texto = texto.strip() != "" and not texto.isspace()
        return validacion_texto
