from app import create_app, db
from app.models import Member, Trainer, Plan, Subscription, ClassSession, Enrollment
from config import Config

# יצירת האפליקציה כדי לקבל גישה ל-DB
app = create_app(Config)


# בתוך init_db.py ודא שזה נראה כך:
def init_database():
    with app.app_context():
        db.drop_all()   # <--- חשוב! כדי למחוק את הטבלאות הישנות
        db.create_all() # ליצור את החדשות עם כל הקשרים
        print("Database tables recreated successfully!")

if __name__ == "__main__":
    init_database()