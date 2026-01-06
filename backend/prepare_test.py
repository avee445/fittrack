from app import create_app, db
from app.models import ClassSession
from config import Config

app = create_app(Config)

with app.app_context():
    # שולפים את השיעור הראשון
    session = ClassSession.query.first()
    if session:
        session.capacity = 1
        db.session.commit()
        print(f"Updated capacity of '{session.title}' to 1.")
    else:
        print("No class found.")