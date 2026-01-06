from flask import Blueprint, jsonify
from app.models import Member, Subscription, Payment, db
from sqlalchemy import func

reports_bp = Blueprint('reports', __name__, url_prefix='/reports')


@reports_bp.route('/dashboard', methods=['GET'])
def dashboard_stats():
    # 1. סה"כ מתאמנים (סופר את כל מי שהוא Member)
    total_members = Member.query.count()

    # 2. מתאמנים פעילים (מי שיש לו מנוי פעיל כרגע)
    active_members = Subscription.query.filter_by(is_active=True).count()

    # 3. סה"כ הכנסות (סיכום של טבלת התשלומים)
    # הפונקציה func.sum מסכמת את עמודת amount
    total_revenue = db.session.query(func.sum(Payment.amount)).scalar() or 0

    return jsonify({
        "total_members": total_members,
        "active_members": active_members,
        "total_revenue": int(total_revenue)  # ממירים למספר שלם יפה
    }), 200