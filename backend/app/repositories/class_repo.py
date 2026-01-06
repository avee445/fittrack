from app.models import ClassSession, Enrollment
from app.repositories.base_repo import BaseRepository

class ClassRepository(BaseRepository):
    def __init__(self):
        super().__init__(ClassSession)

    def get_upcoming_classes(self):
        """שליפת שיעורים עתידיים בלבד"""
        from datetime import datetime
        return self.model.query.filter(self.model.start_time > datetime.now()).all()

    def get_enrollment_count(self, session_id):
        """ספירה כמה רשומים יש לשיעור מסוים"""
        return Enrollment.query.filter_by(session_id=session_id, status='registered').count()