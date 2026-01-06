from flask import Blueprint, request, jsonify
from app.services.class_service import ClassService

classes_bp = Blueprint('classes', __name__, url_prefix='/classes')
service = ClassService()


# --- נתיב חדש: שליפת רשימת השיעורים ---
@classes_bp.route('/', methods=['GET'])
def get_classes():
    classes = service.get_upcoming_classes()
    results = []

    for c in classes:
        # שליפת כמות הנרשמים לכל שיעור
        registered_count = service.class_repo.get_enrollment_count(c.id)

        results.append({
            "id": c.id,
            "title": c.title,
            # המרה לפורמט תאריך יפה שהדפדפן מבין
            "start_time": c.start_time.isoformat(),
            # שימוש בקשר (Relationship) למאמן כדי לשלוף את שמו
            "trainer_name": c.trainer.full_name,
            "capacity": c.capacity,
            "registered": registered_count
        })

    return jsonify(results), 200


# --- הנתיבים הקיימים (נשארים אותו דבר) ---
@classes_bp.route('/<int:session_id>/register', methods=['POST'])
def register_to_class(session_id):
    data = request.get_json()
    member_id = data.get('member_id')
    if not member_id:
        return jsonify({"error": "member_id is required"}), 400
    response, status_code = service.register_member_to_class(member_id, session_id)
    return jsonify(response), status_code


@classes_bp.route('/<int:session_id>/cancel', methods=['POST'])
def cancel_registration(session_id):
    data = request.get_json()
    member_id = data.get('member_id')
    if not member_id:
        return jsonify({"error": "member_id is required"}), 400
    response, status_code = service.cancel_registration(member_id, session_id)
    return jsonify(response), status_code