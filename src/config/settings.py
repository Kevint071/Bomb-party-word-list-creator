class Settings:
    _instance = None
    _paths = {
        "images_dir": "../Images",
        "word_list_file_path": "../word_list.txt",
        "json_file_path": "../image_words.json",
        "text_detector_model": "./models/yolov8n_best.pt",
        "preprocessed_images_dir": "../Preprocessed_Images"
    }

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @property
    def all_paths(self) -> dict:
        return self._paths.copy()

    @property
    def images_dir(self):
        return self._paths["images_dir"]

    @images_dir.setter
    def images_dir(self, nueva_ruta):
        self._paths["images_dir"] = nueva_ruta

    @property
    def word_list_dir(self):
        return self._paths["word_list_file_path"]

    @word_list_dir.setter
    def word_list_file_path(self, nueva_ruta):
        self._paths["word_list_file_path"] = nueva_ruta

    @property
    def json_file_path(self):
        return self._paths["json_file_path"]

    @json_file_path.setter
    def json_file_path(self, nueva_ruta):
        self._paths["json_file_path"] = nueva_ruta

    @property
    def text_detector_model(self):
        return self._paths["text_detector_model"]

    @text_detector_model.setter
    def text_detector_model(self, nueva_ruta):
        self._paths["text_detector_model"] = nueva_ruta

    @property
    def preprocessed_images_dir(self):
        return self._paths["preprocessed_images_dir"]

    @preprocessed_images_dir.setter
    def preprocessed_images_dir(self, nueva_ruta):
        self._paths["preprocessed_images_dir"] = nueva_ruta
