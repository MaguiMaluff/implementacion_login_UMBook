from flask import request, jsonify, Blueprint
from flask_jwt_extended import create_access_token
from database import database  # tu diccionario con usuarios

auth = Blueprint('auth', __name__, url_prefix='/auth')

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

    access_token = create_access_token(identity=usuario.email)

    return jsonify({
        "id": usuario.id,
        "email": usuario.email,
        "access_token": access_token
    }), 200
