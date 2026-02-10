from backend.extensions import db
from datetime import datetime, timezone

from .base import BaseModel

class Enrollment(BaseModel):
    __tablename__ = "enrollments"

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    samples_collected = db.Column(db.Integer, default=0, nullable=False)
    required_samples = db.Column(db.Integer, default=10, nullable=False)

    is_completed = db.Column(db.Boolean, default=False, nullable=False)

    user = db.relationship("User", back_populates="enrollments")

    vein_samples = db.relationship("VeinSample", back_populates="enrollment", cascade="all, delete-orphan")

class VeinSample(BaseModel):
    __tablename__ = "vein_samples"

    enrollment_id = db.Column(db.Integer, db.ForeignKey("enrollments.id"), nullable=False)

    sample_template = db.Column(db.LargeBinary, nullable=False)

    enrollment = db.relationship("Enrollment", back_populates="vein_samples")


class BiometricTemplate(BaseModel):
    __tablename__ = "biometric_templates"

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    template = db.Column(db.LargeBinary, nullable=False)

    algorithm_version = db.Column(db.String, nullable=False)

    is_active = db.Column(db.Boolean, default=True, nullable=False)

    user = db.relationship("User", back_populates="biometric_templates")

class AuthenticationLog(BaseModel):
    __tablename__ = "authentication_logs"

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    input_template_hash = db.Column(db.String, nullable=False)
    matched_template_id = db.Column(db.Integer, nullable=True)

    result = db.Column(db.Enum("SUCCESS", "FAILURE", name="auth_result"), nullable=False)

    similarity_score = db.Column(db.Float, nullable=True)

    timestamp = db.Column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)