from pathlib import Path
from config.settings import Settings


class PathValidator:
    def __init__(self):
        self.settings = Settings()
        self.estado_validacion = False

    def validate_paths(self) -> bool:
        """Valida que las rutas configuradas existan y sean accesibles."""
        self.validate_path(2, self.settings.text_detector_model)
        return self.estado_validacion

    def validate_path(self, level_top: int, path: str) -> None:
        """
        Valida una ruta específica.

        :param level_top: Nivel de directorio desde el cual se calculará la ruta base.
        :param path: Ruta relativa al directorio base del proyecto.

        :return: True si la ruta es válida, False en caso contrario.
        """
        BASE_DIR = Path(__file__).resolve().parents[level_top]

        # Ruta absoluta al archivo del modelo
        ABS_PATH = BASE_DIR / path

        if not ABS_PATH.exists():
            print(f"❌ Ruta no encontrada: {ABS_PATH}")
            self.estado_validacion = False
        

        for key, value in self.settings.all_paths.items():
            if value == path:
                # Reemplazamos la ruta relativa por su absoluta
                setattr(self.settings, key, str(ABS_PATH))
                break
        
        print(f"✅ Ruta validada: {ABS_PATH}")

        self.estado_validacion = True
