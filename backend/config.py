import os
from dotenv import load_dotenv

# טעינת המשתנים מקובץ .env
load_dotenv()


class Config:
    # הגדרות בסיס נתונים
    DB_USER = os.getenv('DB_USER')
    DB_PASSWORD = os.getenv('DB_PASSWORD')
    DB_HOST = os.getenv('DB_HOST')
    DB_NAME = os.getenv('DB_NAME')

    # יצירת שורת החיבור ל-MySQL
    # הפורמט הוא: mysql+pymysql://user:password@host/db_name
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

    # ביטול התראות מיותרות של המערכת
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # מפתח סודי לאבטחת Sessions
    SECRET_KEY = os.getenv('SECRET_KEY')