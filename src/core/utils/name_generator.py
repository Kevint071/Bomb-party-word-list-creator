from datetime import datetime


class NameGenerator:
    """Clase para generar nombres únicos para distintos propósitos"""

    @staticmethod
    def generate_screenshot_name() -> str:
        """Genera un nombre único para una captura de pantalla.

        Returns:
            str: Nombre en formato 'captura_YYYYMMDDHHMMSSX.png'.
        """
        now = datetime.now()
        tenth_of_second = int(now.microsecond / 100000)
        name = f"captura_{now.year}{now.month:02d}{now.day:02d}{now.hour:02d}{now.minute:02d}{now.second:02d}{tenth_of_second}.png"
        return name
