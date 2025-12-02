from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS

db = SQLAlchemy()
migrate = Migrate()


def create_app(config_object="config.DevelopmentConfig"):
    app = Flask(__name__)
    app.config.from_object(config_object)

    db.init_app(app)
    migrate.init_app(app, db)

    # Import after db is initialized
    from .models import User, Role
    from .security import user_datastore
    from flask_security import Security
    security = Security()
    security.init_app(app, user_datastore)

    CORS(
        app,
        resources={r"/api/*": {"origins": app.config.get("CORS_ORIGINS", "*")}},
    )

    from .routes.bookmarks import bp as bookmarks_bp
    app.register_blueprint(bookmarks_bp)

    @app.route("/ping")
    def ping():
        return {"message": "pong"}

    return app
