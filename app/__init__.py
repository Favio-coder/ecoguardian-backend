from flask import Flask
from .routes.user_routes import user_bp

def create_app():
    app = Flask(__name__)

    # Configuración general
    app.config['SECRET_KEY'] = 'clave-secreta'
    app.config['JSON_AS_ASCII'] = False

    # Registrar Blueprints (rutas)
    app.register_blueprint(user_bp, url_prefix='/api/users')

    return app
