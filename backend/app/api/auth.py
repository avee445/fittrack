from flask import Blueprint, request, jsonify
from app.models import BaseUser, Member, Trainer, db

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


@auth_bp.route('/login', methods=['POST'])
def login():
    """התחברות למערכת"""
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "יש להזין אימייל וסיסמה"}), 400

    user = BaseUser.query.filter_by(email=email).first()

    if user and user.check_password(password):
        role = "trainer" if user.type == 'trainer' else "member"
        return jsonify({
            "message": "Login successful",
            "user": {
                "id": user.id,
                "name": user.full_name,
                "email": user.email,
                "role": role
            }
        }), 200

    return jsonify({"error": "שם משתמש או סיסמה שגויים"}), 401


# --- החלק החדש: הרשמה למערכת ---
@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    full_name = data.get('full_name')
    email = data.get('email')
    password = data.get('password')
    phone = data.get('phone')

    # 1. בדיקה שכל השדות קיימים
    if not full_name or not email or not password:
        return jsonify({"error": "חובה למלא שם, אימייל וסיסמה"}), 400

    # 2. בדיקה אם המייל כבר תפוס
    if BaseUser.query.filter_by(email=email).first():
        return jsonify({"error": "כתובת האימייל הזו כבר רשומה במערכת"}), 400

    # 3. יצירת המשתמש החדש (כמתאמן - Member)
    new_member = Member(
        full_name=full_name,
        email=email,
        phone=phone
    )
    new_member.set_password(password)

    try:
        db.session.add(new_member)
        db.session.commit()
        return jsonify({"message": "ההרשמה בוצעה בהצלחה! כעת ניתן להתחבר."}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "שגיאה בשמירת הנתונים"}), 500