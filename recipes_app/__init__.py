from flask import Flask
from .extensions import db, migrate, login_manager
from .config import Config

def create_app(config_class=Config):
    """Application factory that initializes the Flask app, extensions and blueprints"""

    app = Flask(__name__)
    app.config.from_object(config_class)

    # initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # register blueprints
    from .auth.routes import auth_bp
    from .recipes.routes import recipes_bp
    from .main.routes import main_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(recipes_bp)
    app.register_blueprint(main_bp)

    return app
