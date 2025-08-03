import json
from pathlib import Path
from config.settings import Settings


class JSONStorageHandler:
    def __init__(self):
        self.settings = Settings()
        self.json_path = Path(self.settings.json_file_path)

    def load(self) -> dict:
        if not self.json_path.exists():
            return {}

        try:
            with open(self.json_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            print(f"⚠️ El archivo '{self.json_path}' está corrupto o no es válido.")
            return {}

    def save(self, data: dict) -> None:
        try:
            with open(self.json_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
        except IOError as e:
            print(f"❌ Error al guardar el archivo: {e}")

    def get_next_counter(self, data: dict) -> int:
        if not data:
            return 1

        try:
            indices = []

            for key in data:
                if key.startswith("img_"):
                    parts = key.split("_")
                    if len(parts) > 1 and parts[1].isdigit():
                        indices.append(int(parts[1]))

            return max(indices) + 1 if indices else 1
        except (IndexError, ValueError):
            print("⚠️ Claves mal formateadas en el JSON.")
            return len(data) + 1
