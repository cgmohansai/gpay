import os
from datetime import timedelta


class BaseConfig:

    BASE_DIR = os.path.abspath(os.path.dirname(__file__)) # shared configuration

    # Flask
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-change-me")

    # SQLAlchemy
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Flask-Security
    SECURITY_PASSWORD_SALT = os.environ.get("SECURITY_PASSWORD_SALT", "dev-salt-change-me")

    SECURITY_REGISTERABLE = False
    SECURITY_SEND_REGISTER_EMAIL = False
    SECURITY_RECOVERABLE = False
    SECURITY_TRACKABLE = False
    SECURITY_CHANGEABLE = True

    SECURITY_PASSWORD_HASH = "bcrypt"

    # Session / Token settings
    PERMANENT_SESSION_LIFETIME = timedelta(hours=8)


class LocalDevelopmentConfig(BaseConfig):

    INSTANCE_DIR = os.path.join(BaseConfig.BASE_DIR, "instance") # Local / edge deployment config.

    SQLALCHEMY_DATABASE_URI = ("sqlite:///" + os.path.join(INSTANCE_DIR, "database.sqlite"))

    DEBUG = True
