class Settings:
    _instance = None
    _images_dir = "./Images"  # Valor predeterminado
    _word_list_dir = "./Word_list"  # Valor predeterminado

    # Constructor privado patron singleton
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @property
    def images_dir(self) -> str:
        return self._images_dir

    @images_dir.setter
    def images_dir(self, nueva_ruta: str) -> None:
        self._images_dir = nueva_ruta
    
    @property
    def word_list_dir(self) -> str:
        return self._word_list_dir

    @word_list_dir.setter
    def word_list_dir(self, nueva_ruta: str) -> None:
        self._word_list_dir = nueva_ruta