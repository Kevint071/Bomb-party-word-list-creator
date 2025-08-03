from shutil import get_terminal_size


class TerminalUI:
    def update_terminal_size(self):
        """Actualiza las dimensiones actuales de la terminal."""
        size = get_terminal_size()
        self.columns: int = size.columns
        self.lines: int = size.lines

    def print_horizontal_line(self, char='-'):
        """Imprime una línea horizontal que ocupa todo el ancho de la terminal."""
        self.update_terminal_size()
        print(char * self.columns)
