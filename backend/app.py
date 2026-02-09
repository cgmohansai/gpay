from flask import Flask
from flask_cors import CORS

from config import LocalDevelopmentConfig
from extensions import db, security


def create_app():
    app = Flask(__name__)
    CORS(app)

    # Config
    app.config.from_object(LocalDevelopmentConfig)

    # Database
    db.init_app(app)

    from models import User, Role
    from flask_security import SQLAlchemyUserDatastore

    datastore = SQLAlchemyUserDatastore(db, User, Role)
    security.init_app(app, datastore=datastore)

    app.datastore = datastore
    
    with app.app_context():
        db.create_all()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
