from flask import Blueprint, jsonify, request
from app.models import Plan, Subscription, Payment, db
from datetime import datetime, timedelta

plans_bp = Blueprint('plans', __name__, url_prefix='/plans')


@plans_bp.route('/', methods=['GET'])
def get_plans():
    """שליפת כל סוגי המנויים והמחירים"""
    plans = Plan.query.all()
    results = []

    for p in plans:
        results.append({
            "id": p.id,
            "name": p.name,
            "type": p.plan_type,
            "price": p.price,
            "description": f"{p.max_entries} כניסות" if p.max_entries else "ללא הגבלה לחודש",
            "features": ["גישה למכשירים", "מקלחות ולוקרים", "אפליקציה למעקב"]
        })

    return jsonify(results), 200


# --- החלק החדש: ביצוע רכישה ---
@plans_bp.route('/purchase', methods=['POST'])
def purchase_plan():
    data = request.get_json()
    member_id = data.get('member_id')
    plan_id = data.get('plan_id')

    # הערה: בפרויקט אמיתי כאן היינו שולחים את פרטי האשראי לחברת הסליקה
    # card_number = data.get('card_number')

    if not member_id or not plan_id:
        return jsonify({"error": "חסרים פרטים"}), 400

    # 1. משיכת פרטי התוכנית כדי לדעת מחיר ותנאים
    plan = Plan.query.get(plan_id)
    if not plan:
        return jsonify({"error": "תוכנית לא נמצאה"}), 404

    # 2. רישום התשלום (Payment)
    new_payment = Payment(
        member_id=member_id,
        amount=plan.price,
        purpose=f"רכישת {plan.name}",
        payment_date=datetime.utcnow()
    )
    db.session.add(new_payment)

    # 3. חישוב תאריכי המנוי
    start_date = datetime.now().date()
    end_date = None
    remaining = None

    if plan.plan_type == 'monthly':
        # מנוי חודשי - תקף ל-30 יום
        end_date = start_date + timedelta(days=30)
    elif plan.plan_type == 'punch_card':
        # כרטיסייה - תוקף לשנה, מספר כניסות מוגבל
        end_date = start_date + timedelta(days=365)
        remaining = plan.max_entries

    # 4. יצירת המנוי (Subscription)
    new_subscription = Subscription(
        member_id=member_id,
        plan_id=plan.id,
        start_date=start_date,
        end_date=end_date,
        remaining_entries=remaining,
        is_active=True
    )
    db.session.add(new_subscription)

    try:
        db.session.commit()
        return jsonify({"message": "התשלום עבר בהצלחה! המנוי הופעל."}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500