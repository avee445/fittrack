from sqlalchemy import func, desc
from app import db
from app.models import Member, Payment, ClassSession, Enrollment

class ReportService:
    def get_dashboard_stats(self):
        """
        מחזיר תמונת מצב כללית למנהל
        """
        # 1. ספירת מתאמנים (סה"כ ופעילים)
        total_members = Member.query.count()
        active_members = Member.query.filter_by(status='active').count()

        # 2. חישוב הכנסות (סכום כל התשלומים שבוצעו)
        # func.sum יוצר שאילתת SQL של SUM
        total_revenue = db.session.query(func.sum(Payment.amount)).scalar() or 0.0

        return {
            "total_members": total_members,
            "active_members": active_members,
            "total_revenue": total_revenue
        }

    def get_popular_classes(self):
        """
        מחזיר את 5 השיעורים הכי עמוסים (לפי מספר נרשמים)
        """
        # שאילתה מורכבת: מצליבה בין שיעורים להרשמות, סופרת וממיינת
        results = db.session.query(
            ClassSession.title,
            func.count(Enrollment.id).label('enrollment_count')
        ).join(Enrollment).group_by(ClassSession.id).order_by(desc('enrollment_count')).limit(5).all()

        # המרת התוצאה למילון פשוט
        return [{"class": r[0], "count": r[1]} for r in results]