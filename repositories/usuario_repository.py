import json
import os
from models.usuario import Usuario

class UsuarioRepository:
    def __init__(self, filepath="data/usuarios.json"):
        self.filepath = filepath
        self._data = []
        self._load()

    def _load(self):
        if os.path.exists(self.filepath):
            with open(self.filepath, "r", encoding="utf-8") as f:
                raw = json.load(f)
                self._data = [Usuario.from_dict(u) for u in raw]
        else:
            # Default admin user
            self._data = [Usuario("admin", "admin123")]
            self._save()

    def _save(self):
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump([u.to_dict() for u in self._data], f, ensure_ascii=False, indent=2)

    def find_by_username(self, username):
        for u in self._data:
            if u.username == username:
                return u
        return None

    def validate_credentials(self, username, password):
        u = self.find_by_username(username)
        return u is not None and u.password == password

    def add(self, usuario):
        self._data.append(usuario)
        self._save()

    def exists_username(self, username):
        return self.find_by_username(username) is not None
