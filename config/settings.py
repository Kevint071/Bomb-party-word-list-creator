class Settings:
    _instance = None
    _output_dir = "./Images"  # Valor predeterminado

    # Constructor privado patron singleton
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @property
    def output_dir(self) -> str:
        return self._output_dir

    @output_dir.setter
    def output_dir(self, nueva_ruta: str) -> None:
        self._output_dir = nueva_ruta