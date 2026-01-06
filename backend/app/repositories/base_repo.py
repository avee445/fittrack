from app import db
from sqlalchemy.exc import SQLAlchemyError

class BaseRepository:
    def __init__(self, model):
        self.model = model

    def get_all(self):
        """שליפת כל הרשומות"""
        return self.model.query.all()

    def get_by_id(self, id):
        """שליפה לפי מזהה"""
        return self.model.query.get(id)

    def add(self, entity):
        """הוספת רשומה חדשה ושמירה"""
        try:
            db.session.add(entity)
            db.session.commit()
            return entity
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e

    def update(self):
        """שמירת שינויים ברשומה קיימת"""
        try:
            db.session.commit()
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e

    def delete(self, entity):
        """מחיקת רשומה"""
        try:
            db.session.delete(entity)
            db.session.commit()
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e