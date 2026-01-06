from datetime import datetime, timedelta
from app import db
from app.models import Subscription, Plan, Member, Payment  # <--- הוספנו Payment


class SubscriptionService:
    def create_subscription(self, data):
        # 1. בדיקת קיום
        plan = Plan.query.get(data['plan_id'])
        member = Member.query.get(data['member_id'])

        if not plan:
            return {"error": "Plan not found"}, 404
        if not member:
            return {"error": "Member not found"}, 404

        # 2. חישוב תאריכים
        start_date = datetime.now().date()
        end_date = None
        remaining_entries = None

        if plan.plan_type == 'monthly':
            end_date = start_date + timedelta(days=30)
        elif plan.plan_type == 'punch_card':
            end_date = start_date + timedelta(days=365)
            remaining_entries = plan.max_entries

        # 3. יצירת המנוי
        new_sub = Subscription(
            member_id=member.id,
            plan_id=plan.id,
            start_date=start_date,
            end_date=end_date,
            remaining_entries=remaining_entries,
            is_active=True
        )
        db.session.add(new_sub)

        # --- התיקון: יצירת תשלום אוטומטי (כדי שהדוחות יעבדו) ---
        # אנחנו מניחים שהתשלום בוצע ברגע ההרשמה (completed)
        new_payment = Payment(
            subscription=new_sub,  # קישור למנוי החדש
            amount=plan.price,  # המחיר נלקח מהתוכנית
            status='completed',
            paid_at=datetime.utcnow()
        )
        db.session.add(new_payment)
        # ----------------------------------------------------

        db.session.commit()

        return new_sub, 201