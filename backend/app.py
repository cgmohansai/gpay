from flask import Flask
from flask_cors import CORS

from backend.config import LocalDevelopmentConfig
from backend.extensions import db, security


def create_app():
    app = Flask(__name__)
    CORS(app)

    # Config
    app.config.from_object(LocalDevelopmentConfig)

    # Extensions
    db.init_app(app)

    from backend.models import User, Role
    from flask_security import SQLAlchemyUserDatastore

    datastore = SQLAlchemyUserDatastore(db, User, Role)
    security.init_app(app, datastore=datastore)

    app.datastore = datastore

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
