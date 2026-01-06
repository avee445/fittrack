from datetime import datetime
from app.repositories.member_repo import MemberRepository
from app.models import CheckIn, Subscription
from app import db


class CheckinService:
    def __init__(self):
        self.member_repo = MemberRepository()

    def process_checkin(self, member_id):
        """
        בדיקת כניסה: תוקף, יתרה בכרטיסייה, וסטטוס.
        """
        member = self.member_repo.get_by_id(member_id)
        if not member:
            return {"error": "Member not found"}, 404

        # שליפת המנוי הפעיל (זה שאינו מבוטל וכו')
        active_sub = Subscription.query.filter_by(
            member_id=member_id, is_active=True
        ).first()

        rejection_reason = None
        is_approved = False

        # --- לוגיקת האישור/דחייה ---
        if not active_sub:
            rejection_reason = "No active subscription found"

        elif member.status != 'active':
            rejection_reason = f"Member status is {member.status}"

        elif active_sub.end_date and active_sub.end_date < datetime.now().date():
            rejection_reason = "Subscription expired"

        elif active_sub.remaining_entries is not None and active_sub.remaining_entries <= 0:
            rejection_reason = "No remaining entries in punch card"

        else:
            # הכל תקין!
            is_approved = True

            # אם זו כרטיסייה -> מנקבים
            if active_sub.remaining_entries is not None:
                active_sub.remaining_entries -= 1
                db.session.add(active_sub)  # סימון לעדכון

        # --- תיעוד הכניסה (Log) ---
        checkin_record = CheckIn(
            member_id=member_id,
            checkin_time=datetime.now(),
            is_approved=is_approved,
            rejection_reason=rejection_reason
        )

        db.session.add(checkin_record)
        db.session.commit()

        if is_approved:
            return {
                "message": "Access Granted",
                "entries_left": active_sub.remaining_entries
            }, 200
        else:
            return {
                "error": "Access Denied",
                "reason": rejection_reason
            }, 403