from app import create_app, db
from sqlalchemy import text
from config import Config  # <--- הוספנו את זה: ייבוא ההגדרות

# יצירת האפליקציה עם ההגדרות הנכונות
app = create_app(Config)  # <--- הוספנו את Config בסוגריים

with app.app_context():
    print("Forcing database reset...")

    # 1. מכבים את בדיקת הקשרים (כדי למנוע שגיאות של תלות בין טבלאות)
    db.session.execute(text("SET FOREIGN_KEY_CHECKS = 0;"))

    # 2. מוחקים את כל הטבלאות אחת ולתמיד
    db.drop_all()

    # 3. מדליקים חזרה את הבדיקות
    db.session.execute(text("SET FOREIGN_KEY_CHECKS = 1;"))

    # 4. יוצרים מחדש הכל נקי (כולל הטבלאות החדשות והישנות)
    db.create_all()

    print("Database reset successfully! Now run 'python seed.py'.")