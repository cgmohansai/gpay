from typing import Tuple, Optional
import numpy as np

from backend.extensions import db
from backend.models import BiometricTemplate, AuthenticationLog


class AuthenticationService:

    MATCH_THRESHOLD = 0.75

    @staticmethod
    def authenticate(input_template: bytes) -> Tuple[bool, Optional[int], float]:

        active_templates = BiometricTemplate.query.filter_by(is_active=True).all()

        best_score = 0.0
        matched_user_id = None
        matched_template_id = None

        for template in active_templates:
            score = AuthenticationService._compare_templates(
                input_template,
                template.template
            )

            if score > best_score:
                best_score = score
                matched_user_id = template.user_id
                matched_template_id = template.id

        is_authenticated = best_score >= AuthenticationService.MATCH_THRESHOLD

        AuthenticationService._log_attempt(input_template=input_template, matched_template_id=matched_template_id, user_id=matched_user_id if is_authenticated else None, result="SUCCESS" if is_authenticated else "FAILURE", similarity_score=best_score)

        return is_authenticated, matched_user_id if is_authenticated else None, best_score

    @staticmethod
    def _compare_templates(t1: bytes, t2: bytes) -> float:

        v1 = np.frombuffer(t1, dtype=np.float32)
        v2 = np.frombuffer(t2, dtype=np.float32)

        if len(v1) == 0 or len(v2) == 0:
            return 0.0

        dot = np.dot(v1, v2)
        norm = np.linalg.norm(v1) * np.linalg.norm(v2)

        if norm == 0:
            return 0.0

        return float(dot / norm)

    @staticmethod
    def _log_attempt(input_template: bytes, matched_template_id: Optional[int], user_id: Optional[int], result: str, similarity_score: float) -> None:

        log_entry = AuthenticationLog(user_id=user_id, input_template_hash=str(hash(input_template)), matched_template_id=matched_template_id, result=result, similarity_score=similarity_score)

        db.session.add(log_entry)
        db.session.commit()
