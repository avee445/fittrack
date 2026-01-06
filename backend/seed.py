from app import create_app, db
from app.models import BaseUser, Member, Trainer, ClassSession, Plan, Subscription, Payment, Enrollment
from datetime import datetime, timedelta
from config import Config

app = create_app(Config)


def seed_data():
    with app.app_context():
        print("🗑️  מוחק נתונים ישנים...")
        db.drop_all()
        db.create_all()

        # 1. יצירת מנויים
        print("💰  יוצר סוגי מנויים...")
        plan_monthly = Plan(name="מנוי חודשי", price=250, plan_type="monthly", max_entries=None)
        plan_punch = Plan(name="כרטיסייה (10)", price=400, plan_type="punch_card", max_entries=10)

        db.session.add_all([plan_monthly, plan_punch])
        db.session.commit()

        # 2. יצירת צוות
        print("d  יוצר צוות...")
        trainer1 = Trainer(full_name="רון לוי", email="ron@gym.com", phone="050-9999999")
        trainer1.set_password("Ron12345!")

        trainer2 = Trainer(full_name="דנה כהן", email="dana@gym.com", phone="050-1111111")
        trainer2.set_password("Abc12345!")

        db.session.add_all([trainer1, trainer2])
        db.session.commit()

        # 3. יצירת מתאמנים (נוסיף עוד אחד כדי שיהיה מעניין)
        print("👤  יוצר מתאמנים...")
        member1 = Member(full_name="ישראל ישראלי", email="israel@test.com", phone="052-1234567")
        member1.set_password("Abc12345!")

        member2 = Member(full_name="מיכל אהרוני", email="michal@test.com", phone="054-7654321")
        member2.set_password("Abc12345!")

        db.session.add_all([member1, member2])
        db.session.commit()

        # 4. === החלק החדש: יצירת תשלומים ומנויים ל"ישראל" ===
        print("💳  יוצר רכישות ומנויים...")

        # ישראל קנה מנוי חודשי
        payment1 = Payment(member_id=member1.id, amount=250, purpose="רכישת מנוי חודשי")
        sub1 = Subscription(
            member_id=member1.id,
            plan_id=plan_monthly.id,
            start_date=datetime.now().date(),
            end_date=datetime.now().date() + timedelta(days=30),
            is_active=True
        )

        # מיכל קנתה כרטיסייה
        payment2 = Payment(member_id=member2.id, amount=400, purpose="רכישת כרטיסייה")
        sub2 = Subscription(
            member_id=member2.id,
            plan_id=plan_punch.id,
            start_date=datetime.now().date(),
            end_date=datetime.now().date() + timedelta(days=365),
            remaining_entries=10,
            is_active=True
        )

        db.session.add_all([payment1, sub1, payment2, sub2])
        db.session.commit()

        # 5. יצירת שיעורים והרשמות
        print("📅  יוצר שיעורים והרשמות...")
        now = datetime.now()

        session1 = ClassSession(
            title="אימון HIIT עצים",
            trainer_id=trainer1.id,
            start_time=now.replace(hour=18, minute=0, second=0),
            end_time=now.replace(hour=19, minute=0, second=0),
            capacity=20
        )

        session2 = ClassSession(
            title="יוגה למתחילים",
            trainer_id=trainer2.id,
            start_time=(now + timedelta(days=1)).replace(hour=8, minute=0),
            end_time=(now + timedelta(days=1)).replace(hour=9, minute=0),
            capacity=15
        )

        db.session.add_all([session1, session2])
        db.session.commit()

        # רושמים את ישראל לשיעור אחד (כדי שיופיע לו בלוח)
        enrollment1 = Enrollment(member_id=member1.id, session_id=session1.id)
        db.session.add(enrollment1)
        db.session.commit()

        print("✅  הנתונים נוצרו בהצלחה!")


if __name__ == '__main__':
    seed_data()