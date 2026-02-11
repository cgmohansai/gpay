from flask import Blueprint, request, jsonify

from backend.services.authentication import AuthenticationService

auth_bp = Blueprint("authentication", __name__, url_prefix="/auth")


@auth_bp.route("/verify", methods=["POST"])
def authenticate():
    data = request.get_json()
    sample = bytes.fromhex(data.get("sample"))

    is_authenticated, user_id, score = AuthenticationService.authenticate(sample)

    return jsonify({
        "authenticated": is_authenticated,
        "user_id": user_id,
        "similarity_score": score
    })
