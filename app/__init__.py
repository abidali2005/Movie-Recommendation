from flask import Flask
from flask_cors import CORS
import psycopg2
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager

bcrypt = Bcrypt()
jwt = JWTManager()

def get_db_connection():
    conn = psycopg2.connect(
        host = 'localhost',
        database = 'moviedb',
        user = 'postgres',
        password = '1234'
    )
    return conn
def create_app():
    app = Flask(__name__)
    CORS(app)
    app.config["JWT_SECRET_KEY"] = "super-secret-key-change-this" 
    bcrypt.init_app(app)
    jwt.init_app(app)
    # Import and register blueprints
    from app.routes.recommend import recommend_bp
    from app.routes.auth import auth_bp
    app.register_blueprint(recommend_bp)
    app.register_blueprint(auth_bp)

    return app
