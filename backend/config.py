class BaseConfig:
    SECRET_KEY = "dev-secret-key-change"
    SECURITY_PASSWORD_SALT = "dev-password-salt-change"

    SQLALCHEMY_DATABASE_URI = "sqlite:///app.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    WTF_CSRF_ENABLED = False

    SECURITY_REGISTERABLE = True
    SECURITY_RECOVERABLE = False
    SECURITY_CONFIRMABLE = False
    SECURITY_SEND_REGISTER_EMAIL = False

    SECURITY_API_ENABLED = True
    SECURITY_JSONIFY_LOGIN = True
    SECURITY_JSONIFY_REGISTRATION = True

    SECURITY_TOKEN_AUTHENTICATION_HEADER = "Authentication-Token"
    SECURITY_TOKEN_MAX_AGE = None
    SECURITY_BACKWARDS_COMPAT_AUTH_TOKEN = True

    CORS_ORIGINS = ["http://localhost:5173"]


class DevelopmentConfig(BaseConfig):
    DEBUG = True
