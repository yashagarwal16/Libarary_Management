import json
import os


class FileHandler:
    def __init__(self, filepath):
        self.filepath = filepath
        self._ensure_file()

    def _ensure_file(self):
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w") as f:
                json.dump([], f)

    def read(self):
        with open(self.filepath, "r") as f:
            return json.load(f)

    def write(self, data):
        with open(self.filepath, "w") as f:
            json.dump(data, f, indent=4)
