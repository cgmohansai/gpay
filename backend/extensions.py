from flask_sqlalchemy import SQLAlchemy
from flask_security import Security

# Database (single global instance)
db = SQLAlchemy()

# Flask-Security (admin login & roles)
security = Security()
