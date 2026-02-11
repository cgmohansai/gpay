from typing import List
import numpy as np

from backend.extensions import db
from backend.models import Enrollment, VeinSample, BiometricTemplate


class EnrollmentService:

    REQUIRED_SAMPLES = 10
    ALGORITHM_VERSION = "v1.0"

    @staticmethod
    def start_enrollment(user_id: int) -> Enrollment:
        enrollment = Enrollment(user_id=user_id, samples_collected=0, required_samples=EnrollmentService.REQUIRED_SAMPLES, is_completed=False)

        db.session.add(enrollment)
        db.session.commit()

        return enrollment

    @staticmethod
    def add_sample(enrollment_id: int, sample_template: bytes) -> Enrollment:

        enrollment = Enrollment.query.get(enrollment_id)

        if not enrollment:
            raise ValueError("Enrollment not found")

        if enrollment.is_completed:
            raise ValueError("Enrollment already completed")

        if enrollment.samples_collected >= enrollment.required_samples:
            raise ValueError("Required samples already collected")

        sample = VeinSample(enrollment_id=enrollment.id, sample_template=sample_template)

        db.session.add(sample)
        enrollment.samples_collected += 1

        db.session.commit()

        return enrollment

    @staticmethod
    def finalize_enrollment(enrollment_id: int) -> BiometricTemplate:

        enrollment = Enrollment.query.get(enrollment_id)

        if not enrollment:
            raise ValueError("Enrollment not found")

        if enrollment.is_completed:
            raise ValueError("Enrollment already finalized")

        samples = enrollment.vein_samples

        if len(samples) < enrollment.required_samples:
            raise ValueError("Not enough samples collected")

        averaged_template = EnrollmentService._average_templates([s.sample_template for s in samples])

        biometric_template = BiometricTemplate(user_id=enrollment.user_id, template=averaged_template, algorithm_version=EnrollmentService.ALGORITHM_VERSION, is_active=True)

        enrollment.is_completed = True

        db.session.add(biometric_template)
        db.session.commit()

        return biometric_template

    @staticmethod
    def _average_templates(templates: List[bytes]) -> bytes:

        if not templates:
            raise ValueError("No templates provided")

        vectors = [np.frombuffer(t, dtype=np.float32) for t in templates]

        stacked = np.vstack(vectors)
        averaged = np.mean(stacked, axis=0)

        norm = np.linalg.norm(averaged)
        if norm != 0:
            averaged = averaged / norm

        return averaged.astype(np.float32).tobytes()
