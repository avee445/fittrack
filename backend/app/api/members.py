from flask import Blueprint, jsonify
from app.models import Member, Enrollment, ClassSession, CheckIn, Subscription, Plan, db
from datetime import datetime

members_bp = Blueprint('members', __name__, url_prefix='/members')


# --- נתיב חדש: שליפת כל המתאמנים והמנויים שלהם (עבור דף ניהול) ---
@members_bp.route('/all', methods=['GET'])
def get_all_members_details():
    members = Member.query.all()
    results = []

    for m in members:
        # שליפת המנוי הפעיל (אם יש)
        active_sub = Subscription.query.filter_by(member_id=m.id, is_active=True).first()

        sub_details = None
        if active_sub:
            # משיכת שם התוכנית
            plan = Plan.query.get(active_sub.plan_id)
            sub_details = {
                "id": active_sub.id,
                "plan_name": plan.name if plan else "Unknown",
                "end_date": active_sub.end_date.isoformat() if active_sub.end_date else "ללא הגבלה",
                "remaining": active_sub.remaining_entries
            }

        results.append({
            "id": m.id,
            "full_name": m.full_name,
            "email": m.email,
            "phone": m.phone,
            "subscription": sub_details
        })

    return jsonify(results), 200


# --- שאר הנתיבים (נשארים אותו דבר, רק לוודא שהם שם) ---

@members_bp.route('/<int:member_id>/enrollments', methods=['GET'])
def get_member_enrollments(member_id):
    # ... (הקוד הקודם שלך להרשמות) ...
    member = Member.query.get_or_404(member_id)
    results = []
    for enrollment in member.enrollments:
        if enrollment.status == 'cancelled': continue
        session = ClassSession.query.get(enrollment.session_id)
        if session.start_time > datetime.now():
            results.append({
                "session_id": session.id,
                "title": session.title,
                "start_time": session.start_time.isoformat(),
                "status": enrollment.status,
                "trainer": session.trainer.full_name
            })
    return jsonify(results), 200


@members_bp.route('/<int:member_id>/checkin', methods=['POST'])
def checkin(member_id):
    # ... (הקוד הקודם שלך לצ'ק אין) ...
    # (העתקתי את הלוגיקה המקוצרת כדי לחסוך מקום, תשאיר את הלוגיקה המלאה שלך אם יש)
    member = Member.query.get_or_404(member_id)
    active_sub = Subscription.query.filter_by(member_id=member.id, is_active=True).first()

    if not active_sub: return jsonify({"reason": "אין מנוי פעיל"}), 400
    if active_sub.end_date and active_sub.end_date < datetime.now().date(): return jsonify({"reason": "פג תוקף"}), 400
    if active_sub.remaining_entries is not None and active_sub.remaining_entries <= 0: return jsonify(
        {"reason": "נגמרה כרטיסייה"}), 400

    if active_sub.remaining_entries: active_sub.remaining_entries -= 1

    db.session.add(CheckIn(member_id=member.id))
    db.session.commit()
    return jsonify({"message": "הכניסה אושרה"}), 200