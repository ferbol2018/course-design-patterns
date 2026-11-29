
import json
from pathlib import Path


class JsonRepository:
    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def read(self):
        with self.file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def write(self, data):
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
