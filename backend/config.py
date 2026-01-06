import os
from dotenv import load_dotenv

# טעינת משתנים מקובץ .env (רק כשמריצים במחשב המקומי)
load_dotenv()


class Config:
    # 1. קודם כל ננסה לקחת כתובת מלאה מהסביבה (עבור Render)
    database_url = os.getenv('DATABASE_URL')

    if database_url:
        # Render נותן כתובת שמתחילה ב-postgres:// אבל הספרייה שלנו צריכה postgresql://
        # התיקון הקטן הזה מסדר את זה:
        SQLALCHEMY_DATABASE_URI = database_url.replace("postgres://", "postgresql://")
    else:
        # 2. אם אין כתובת בענן, נשתמש ב-MySQL המקומי (כמו שהיה עד עכשיו)
        DB_USER = os.getenv('DB_USER')
        DB_PASSWORD = os.getenv('DB_PASSWORD')
        DB_HOST = os.getenv('DB_HOST')
        DB_NAME = os.getenv('DB_NAME')

        SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

    # הגדרות נוספות
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv('SECRET_KEY', 'my_default_secret_key')