import json
import os

class BaseRepository:
    def __init__(self, filepath, from_dict_fn):
        self.filepath = filepath
        self.from_dict_fn = from_dict_fn
        self._data = []
        self._load()

    def _load(self):
        if os.path.exists(self.filepath):
            with open(self.filepath, "r", encoding="utf-8") as f:
                raw = json.load(f)
                self._data = [self.from_dict_fn(item) for item in raw]
        else:
            self._data = []

    def _save(self):
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump([item.to_dict() for item in self._data], f, ensure_ascii=False, indent=2)

    def get_all(self):
        return list(self._data)

    def add(self, entity):
        self._data.append(entity)
        self._save()

    def remove(self, entity):
        self._data.remove(entity)
        self._save()
