from flask import Flask
from flask_cors import CORS

from backend.config import LocalDevelopmentConfig
from backend.extensions import db, security
from backend.api.enrollment import enrollment_bp
from backend.api.authentication import auth_bp
from backend.models import User, Role
from flask_security import SQLAlchemyUserDatastore

def create_app():
    app = Flask(__name__)
    CORS(app)

    # Config
    app.config.from_object(LocalDevelopmentConfig)

    # Extensions
    db.init_app(app)

    datastore = SQLAlchemyUserDatastore(db, User, Role)
    security.init_app(app, datastore=datastore)

    app.register_blueprint(enrollment_bp)
    app.register_blueprint(auth_bp)

    app.datastore = datastore

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
