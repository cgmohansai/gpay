from flask import Blueprint, request, jsonify

from backend.services.enrollment import EnrollmentService

enrollment_bp = Blueprint("enrollment", __name__, url_prefix="/enrollment")


@enrollment_bp.route("/start", methods=["POST"])
def start_enrollment():
    data = request.get_json()
    user_id = data.get("user_id")

    enrollment = EnrollmentService.start_enrollment(user_id)

    return jsonify({
        "enrollment_id": enrollment.id
    }), 201


@enrollment_bp.route("/add-sample", methods=["POST"])
def add_sample():
    data = request.get_json()
    enrollment_id = data.get("enrollment_id")
    sample = bytes.fromhex(data.get("sample"))

    enrollment = EnrollmentService.add_sample(enrollment_id, sample)

    return jsonify({
        "samples_collected": enrollment.samples_collected
    })


@enrollment_bp.route("/finalize", methods=["POST"])
def finalize_enrollment():
    data = request.get_json()
    enrollment_id = data.get("enrollment_id")

    template = EnrollmentService.finalize_enrollment(enrollment_id)

    return jsonify({
        "template_id": template.id
    })
