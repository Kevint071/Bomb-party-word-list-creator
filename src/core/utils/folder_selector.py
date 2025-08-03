from tkinter import Tk, filedialog
import os
from config.settings import Settings


class FolderDialog:
    """Clase auxiliar para manejar diálogos y validaciones de carpetas."""

    @staticmethod
    def abrir_dialogo(mensaje: str, ruta_inicial: str) -> str:
        """Abre un diálogo de Tkinter para seleccionar una carpeta."""
        root = Tk()
        root.withdraw()
        ruta = filedialog.askdirectory(title=mensaje, initialdir=ruta_inicial)
        root.destroy()
        return ruta

    @staticmethod
    def validar_ruta(ruta: str, ruta_predeterminada: str) -> bool:
        """Valida si la ruta seleccionada es una carpeta válida."""
        if not ruta:
            print(
                f"🛑 No se seleccionó ninguna carpeta. Usando: {ruta_predeterminada}")
            return False
        if not os.path.isdir(ruta):
            print(f"❌ La ruta seleccionada no es una carpeta válida: {ruta}")
            return False
        return True

    @staticmethod
    def validar_tipo(tipo: str, configs: dict) -> str:
        """Valida que el tipo de carpeta sea válido."""
        if tipo not in configs:
            raise ValueError(
                f"Tipo de carpeta no válido: {tipo}. Opciones: {list(configs.keys())}")
        return tipo


class FolderSelector:
    """Clase para seleccionar carpetas mediante un diálogo de Tkinter."""

    def __init__(self):
        """Inicializa el selector de carpetas con configuraciones."""
        self.settings = Settings()
        self.folder_configs = {
            "images": {
                "mensaje": "Selecciona la carpeta donde guardar las capturas...",
                "current_dir": self.settings.images_dir
            },
            "word_list": {
                "mensaje": "Selecciona la carpeta donde guardar la lista de palabras...",
                "current_dir": self.settings.word_list_file_path
            }
        }
        self.dialog = FolderDialog()

    def select_folder(self, folder_type: str) -> None:
        """Selecciona una carpeta y actualiza la configuración."""

        folder_type = self.dialog.validar_tipo(
            folder_type,
            self.folder_configs
        )

        config = self.folder_configs[folder_type]
        mensaje = config["mensaje"]
        current_dir = config["current_dir"]

        print(f"\n📂 {mensaje}")

        ruta = self.dialog.abrir_dialogo(mensaje, current_dir)

        if self.dialog.validar_ruta(ruta, current_dir):
            # Asignar la ruta seleccionada a Settings
            self.folder_configs[folder_type]["current_dir"] = ruta
        else:
            ruta = current_dir

        print(f"✅ Carpeta seleccionada: {ruta}")
