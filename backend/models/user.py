import uuid
from flask_security.core import UserMixin, RoleMixin
from backend.extensions import db

from .base import BaseModel

class User(BaseModel, UserMixin):
    __tablename__ = "users"

    uuid = db.Column(db.String, unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String, nullable=False)
    dob = db.Column(db.Date, nullable=True)
    
    # fallback authentication (manual password)
    password = db.Column(db.String, nullable=False)
    
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    
    # flask-security
    fs_uniquifier = db.Column(db.String, unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
    
    # relationships
    roles = db.relationship("Role", secondary="user_roles", backref="users", lazy="joined")
    enrollments = db.relationship("Enrollment", back_populates="user", cascade="all, delete-orphan")
    biometric_templates = db.relationship("BiometricTemplate", back_populates="user", cascade="all, delete-orphan")

class Role(BaseModel, RoleMixin):
    __tablename__ = "roles"

    name = db.Column(db.String, unique=True, nullable=False)
    description = db.Column(db.String)

class UserRoles(BaseModel):
    __tablename__ = "user_roles"

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    role_id = db.Column(db.Integer, db.ForeignKey("roles.id"), nullable=False)