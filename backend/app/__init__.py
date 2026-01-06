from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

db = SQLAlchemy()

def create_app(config_class=None):
    # יצירת מופע של Flask
    app = Flask(__name__)

    # טעינת ההגדרות מקובץ הקונפיגורציה
    if config_class:
        app.config.from_object(config_class)

     # הפעלת CORS לכל הנתיבים - מאפשר ל-React לדבר עם השרת
    CORS(app)
    # חיבור מסד הנתונים לאפליקציה
    db.init_app(app)

    # --- רישום ה-Blueprints ---

    # שים לב: מחקתי מכאן את app.routes כי הוא כבר לא קיים/לא בשימוש

    # נתיבי השיעורים (החדש - שעובד עם ה-Controller וה-Service)
    from app.api.classes import classes_bp
    app.register_blueprint(classes_bp)

    from app.api.members import members_bp
    app.register_blueprint(members_bp)

    # ... (אחרי members_bp)
    from app.api.workouts import workouts_bp
    app.register_blueprint(workouts_bp)

    # ... (אחרי workouts_bp)

    from app.api.subscriptions import subscriptions_bp
    app.register_blueprint(subscriptions_bp)

    # ... (אחרי subscriptions_bp)

    from app.api.reports import reports_bp
    app.register_blueprint(reports_bp)

    # הוספנו למטה את ה-Auth החדש, תכף ניצור אותו
    from app.api.auth import auth_bp
    app.register_blueprint(auth_bp)

    from app.api.plans import plans_bp
    app.register_blueprint(plans_bp)
    # --- נתיב בדיקה כללי ---
    @app.route('/health')
    def health_check():
        return {"status": "success", "message": "Server is running!"}

    return app