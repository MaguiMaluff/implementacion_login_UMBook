from werkzeug.security import generate_password_hash, check_password_hash

class Usuario:
    def __init__(self, id, nombre, telefono, email, password, rol="null"):
        self.id = id
        self.nombre = nombre
        self.telefono = telefono
        self.email = email
        self.password_hash = generate_password_hash(password)
        self.rol = rol

    def validate_pass(self, password):
        return check_password_hash(self.password_hash, password)

    def to_json(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "telefono": self.telefono,
            "email": self.email,
            "rol": self.rol
        }

    def to_json_complete(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email
        }
