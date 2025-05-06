from datetime import datetime
from tkinter import Tk, filedialog


class Utilidades:
    @staticmethod
    def generar_nombre_captura() -> str:
        ahora = datetime.now()
        decima_segundo = int(ahora.microsecond / 100000)

        nombre = f"captura_{ahora.year}{ahora.month:02d}{ahora.day:02d}{ahora.hour:02d}{ahora.minute:02d}{ahora.second:02d}{decima_segundo}.png"
        return nombre

    @staticmethod
    def seleccionar_carpeta(default_dir: str) -> str:
        """Muestra un diálogo para seleccionar la carpeta de guardado.

        Params:
            default_dir: Ruta de la carpeta predeterminada para el diálogo.

        Returns:
            str: Ruta de la carpeta seleccionada o default_dir si se cancela.
        """
        root = Tk()
        root.withdraw()  # Oculta la ventana principal de Tkinter
        print("📂 Selecciona la carpeta donde guardar las capturas...")
        carpeta = filedialog.askdirectory(
            initialdir=default_dir,
            title="Seleccionar carpeta para capturas"
        )
        root.destroy()

        if carpeta:
            print(f"✅ Carpeta seleccionada: {carpeta}\n")
            return carpeta
        else:
            print(f"🛑 No se seleccionó ninguna carpeta. Usando ruta {default_dir}\n")
            return default_dir
