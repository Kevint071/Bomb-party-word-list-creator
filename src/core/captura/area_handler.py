class AreaHandler:
    """Valida y calcula dimensiones del área seleccionada."""

    @staticmethod
    def validar_area(x1: int, y1: int, x2: int, y2: int) -> bool:
        """Verifica si el área seleccionada cumple con el tamaño mínimo."""
        MIN_AREA = 10
        width: int = abs(x2 - x1)
        height: int = abs(y2 - y1)

        if x1 == x2 and y1 == y2:
            print("  👆 Acción: Click detectado\n")
            return False
        elif width < MIN_AREA or height < MIN_AREA:
            print(
                f"  🤏 Área muy pequeña: {width}x{height}. Mínimo {MIN_AREA}x{MIN_AREA} píxeles.\n")
            return False
        return True

    @staticmethod
    def calcular_area(x1: int, y1: int, x2: int, y2: int) -> tuple[int, int, int, int]:
        """Calcula coordenadas y dimensiones del área seleccionada."""
        left = min(x1, x2)
        top = min(y1, y2)
        width = abs(x2 - x1)
        height = abs(y2 - y1)
        return left, top, width, height
