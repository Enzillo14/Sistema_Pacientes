from models.usuario import Usuario

class AuthService:
    def __init__(self, usuario_repo):
        self.repo = usuario_repo

    def login(self, username, password):
        if not username.strip() or not password.strip():
            raise ValueError("Usuario y contraseña son obligatorios.")
        if not self.repo.validate_credentials(username.strip(), password.strip()):
            raise ValueError("Credenciales incorrectas.")
        return True

    def registrar_usuario(self, username, password):
        if not username.strip() or not password.strip():
            raise ValueError("Usuario y contraseña son obligatorios.")
        if self.repo.exists_username(username.strip()):
            raise ValueError(f"El usuario '{username}' ya existe.")
        u = Usuario(username.strip(), password.strip())
        self.repo.add(u)
        return u
