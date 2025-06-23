from usuario import Usuario

# Diccionario actuando como base de datos (clave = email)
database = {
    "test@correo.com": Usuario(
        id=1,
        nombre="Juan Pérez",
        telefono="1234567890",
        email="test@correo.com",
        password="1234",  
        rol="admin"
    )
}
