class Usuario:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def to_dict(self):
        return {"username": self.username, "password": self.password}

    @staticmethod
    def from_dict(data):
        return Usuario(data["username"], data["password"])
