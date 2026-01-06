from app.models import Member
from app.repositories.base_repo import BaseRepository

class MemberRepository(BaseRepository):
    def __init__(self):
        super().__init__(Member)

    def get_by_email(self, email):
        """פונקציה ייחודית רק למתאמנים - חיפוש לפי אימייל"""
        return self.model.query.filter_by(email=email).first()

    def get_active_members(self):
        """שליפת כל המתאמנים הפעילים"""
        return self.model.query.filter_by(status='active').all()