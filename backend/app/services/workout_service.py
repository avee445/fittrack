from app import db
from app.models import WorkoutPlan, WorkoutItem, Member, Trainer,WorkoutLog


class WorkoutService:
    def create_plan(self, data):
        """
        יצירת תוכנית אימון חדשה עם כל התרגילים שלה בפעולה אחת.
        """
        # 1. בדיקה שהמתאמן והמאמן קיימים
        member = Member.query.get(data['member_id'])
        trainer = Trainer.query.get(data['trainer_id'])

        if not member or not trainer:
            return {"error": "Member or Trainer not found"}, 404

        # 2. יצירת ה"כותרת" (התוכנית)
        new_plan = WorkoutPlan(
            member_id=data['member_id'],
            trainer_id=data['trainer_id'],
            title=data['title'],
            is_active=True
        )
        db.session.add(new_plan)
        db.session.flush()  # חשוב! שומר זמנית כדי לקבל את ה-ID של התוכנית החדשה

        # 3. יצירת התרגילים (הילדים) וחיבורם לתוכנית
        for exercise_data in data['exercises']:
            new_item = WorkoutItem(
                plan_id=new_plan.id,  # שימוש ב-ID שקיבלנו מה-flush
                exercise_name=exercise_data['exercise_name'],
                sets=exercise_data['sets'],
                reps=exercise_data['reps'],
                target_weight=exercise_data.get('target_weight'),
                notes=exercise_data.get('notes')
            )
            db.session.add(new_item)

        # 4. שמירה סופית של הכל
        db.session.commit()

        return new_plan, 201

    def get_member_plans(self, member_id):
        """שליפת כל התוכניות של מתאמן"""
        plans = WorkoutPlan.query.filter_by(member_id=member_id).all()
        return plans

    def log_performance(self, data):
        """
        תיעוד ביצוע בפועל ע"י מתאמן
        """
        # בדיקה שהמתאמן קיים
        member = Member.query.get(data['member_id'])
        if not member:
            return {"error": "Member not found"}, 404

        # יצירת הלוג
        new_log = WorkoutLog(
            member_id=data['member_id'],
            exercise_name=data['exercise_name'],
            sets_done=data['sets_done'],
            reps_done=data['reps_done'],
            weight_used=data['weight_used']
        )

        db.session.add(new_log)
        db.session.commit()
        return new_log, 201

    def get_member_history(self, member_id):
        """
        צפייה בהיסטוריה/התקדמות
        """
        logs = WorkoutLog.query.filter_by(member_id=member_id).order_by(WorkoutLog.performed_at.desc()).all()
        return logs, 200