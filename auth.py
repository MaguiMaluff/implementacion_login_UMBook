from flask import request, jsonify, Blueprint
from flask_jwt_extended import create_access_token
from database import database  # el diccionario
from usuario import Usuario

auth = Blueprint('auth', __name__, url_prefix='/auth')

# LOGIN
@auth.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    usuario = database.get(email)

    if not usuario:
        return jsonify({"msg": "Usuario no encontrado"}), 404

    if not usuario.validate_pass(password):
        return jsonify({"msg": "Contraseña incorrecta"}), 401

    return jsonify({
        "id": usuario.id,
        "email": usuario.email,
    }), 200