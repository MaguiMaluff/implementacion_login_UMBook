from flask import Flask, render_template
from auth import auth  # tu blueprint
import os

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'super-secret'

    # Registrar blueprint
    app.register_blueprint(auth)

    # Rutas para renderizar páginas HTML
    @app.route('/')
    def home():
        return render_template('login.html')

    @app.route('/welcome')
    def welcome():
        return render_template('welcome.html')

    return app

# Correr la app
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=int(os.getenv('PORT', 5000)))
