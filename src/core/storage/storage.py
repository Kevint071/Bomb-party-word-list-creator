from pathlib import Path
from typing import Tuple

from core.utils import TextValidator
from .json_handler import JSONStorageHandler


class Storage:
    """Singleton para manejar el almacenamiento de imágenes con sus palabras asociadas."""

    _instance = None
    _initialized: bool = False

    def __new__(cls) -> 'Storage':
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self) -> None:
        if self._initialized:
            return

        self.text_validator = TextValidator()
        self.json_handler = JSONStorageHandler()

        self._images: dict = self.json_handler.load()
        self._added_words: set[str] = set()
        self._counter: int = self.json_handler.get_next_counter(self._images)

        self._initialized = True

    def add_image(self, words: Tuple[str], path: Path) -> None:
        self._images[f"img_{self._counter}"] = {
            "word_list": list(words),
            "image": str(path)
        }

        self._added_words.update(words)
        self._counter += 1
        self.json_handler.save(self._images)

    def remove_image(self, tag: str) -> None:
        if tag in self._images:
            del self._images[tag]
            self.json_handler.save(self._images)

    def list_images(self) -> dict:
        return dict(self._images)
