from app.repositories.class_repo import ClassRepository
from app.repositories.member_repo import MemberRepository
from app.models import Enrollment
from app import db


class ClassService:
    def __init__(self):
        self.class_repo = ClassRepository()
        self.member_repo = MemberRepository()

    def register_member_to_class(self, member_id, session_id):
        """
        רשימת מתאמן לשיעור.
        מנהל אוטומטית את הלוגיקה של רשימת ההמתנה.
        """
        # 1. שליפת השיעור והמתאמן
        session = self.class_repo.get_by_id(session_id)
        member = self.member_repo.get_by_id(member_id)

        if not session or not member:
            return {"error": "Class or Member not found"}, 404

        # 2. בדיקה אם כבר רשום
        existing_enrollment = Enrollment.query.filter_by(
            member_id=member_id, session_id=session_id
        ).first()

        if existing_enrollment:
            if existing_enrollment.status == 'cancelled':
                # אם היה רשום וביטל - נמשיך בתהליך הרישום מחדש
                pass
            else:
                return {"error": "Member already registered or on waitlist"}, 400

        # 3. בדיקת מקום פנוי
        registered_count = self.class_repo.get_enrollment_count(session_id)

        if registered_count < session.capacity:
            # יש מקום! רושמים רגיל
            status = 'registered'
            waitlist_pos = None
            message = "Registration successful!"
        else:
            # אין מקום! נכנסים לרשימת המתנה
            status = 'waitlist'
            # חישוב המיקום בתור (מספר הממתינים הקיימים + 1)
            current_waitlist = Enrollment.query.filter_by(
                session_id=session_id, status='waitlist'
            ).count()
            waitlist_pos = current_waitlist + 1
            message = f"Class is full. Added to waitlist at position {waitlist_pos}."

        # 4. יצירה או עדכון של הרישום
        if existing_enrollment:
            existing_enrollment.status = status
            existing_enrollment.waitlist_position = waitlist_pos
            # שימוש ב-repo לשמירה (BaseRepo)
            self.class_repo.update()
        else:
            new_enrollment = Enrollment(
                member_id=member_id,
                session_id=session_id,
                status=status,
                waitlist_position=waitlist_pos
            )
            self.class_repo.add(new_enrollment)

        return {
            "message": message,
            "status": status,
            "waitlist_position": waitlist_pos
        }, 200

    def get_upcoming_classes(self):
        """שליפת שיעורים עתידיים להצגה באתר"""
        return self.class_repo.get_upcoming_classes()

    def cancel_registration(self, member_id, session_id):
        """
        ביטול רישום לשיעור.
        אם מתפנה מקום, מכניס את הראשון ברשימת ההמתנה.
        """
        enrollment = Enrollment.query.filter_by(
            member_id=member_id, session_id=session_id
        ).first()

        if not enrollment or enrollment.status == 'cancelled':
            return {"error": "Registration not found"}, 404

        previous_status = enrollment.status

        # ביטול הרישום הנוכחי
        enrollment.status = 'cancelled'
        enrollment.waitlist_position = None
        self.class_repo.update()

        # אם מישהו ביטל מקום מאושר (לא סתם יצא מהמתנה), צריך להקפיץ את הבא בתור
        if previous_status == 'registered':
            self._promote_from_waitlist(session_id)

        return {"message": "Registration cancelled successfully"}, 200

    def _promote_from_waitlist(self, session_id):
        """
        פונקציה פנימית (Private) לניהול הקידום בתור.
        """
        # שולף את הראשון בתור (זה שיש לו position = 1)
        next_in_line = Enrollment.query.filter_by(
            session_id=session_id, status='waitlist', waitlist_position=1
        ).first()

        if next_in_line:
            # מקדם אותו ל-registered
            next_in_line.status = 'registered'
            next_in_line.waitlist_position = None
            self.class_repo.update()
            print(f"Promoted member {next_in_line.member_id} from waitlist!")

            # מעדכן את המיקום של כל שאר הממתינים (2 נהיה 1, 3 נהיה 2...)
            remaining_waitlist = Enrollment.query.filter_by(
                session_id=session_id, status='waitlist'
            ).all()

            for waiter in remaining_waitlist:
                if waiter.waitlist_position and waiter.waitlist_position > 1:
                    waiter.waitlist_position -= 1

            self.class_repo.update()