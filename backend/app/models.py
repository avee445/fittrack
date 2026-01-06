from app import db
from datetime import datetime


# --- מחלקת הבסיס למשתמשים ---
class BaseUser(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    password = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    type = db.Column(db.String(50))

    __mapper_args__ = {
        'polymorphic_identity': 'user',
        'polymorphic_on': type
    }

    def set_password(self, password):
        self.password = password

    def check_password(self, password):
        return self.password == password


# --- מתאמן (Member) ---
class Member(BaseUser):
    __tablename__ = 'members'
    id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)

    enrollments = db.relationship('Enrollment', backref='member', lazy=True)
    subscriptions = db.relationship('Subscription', backref='member', lazy=True)
    workout_plans = db.relationship('WorkoutPlan', backref='member', lazy=True)
    checkins = db.relationship('CheckIn', backref='member', lazy=True)
    workout_logs = db.relationship('WorkoutLog', backref='member', lazy=True)

    __mapper_args__ = {
        'polymorphic_identity': 'member',
    }


# --- מאמן (Trainer) ---
class Trainer(BaseUser):
    __tablename__ = 'trainers'
    id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)

    classes = db.relationship('ClassSession', backref='trainer', lazy=True)

    __mapper_args__ = {
        'polymorphic_identity': 'trainer',
    }


# --- שיעורים (ClassSession) ---
class ClassSession(db.Model):
    __tablename__ = 'class_sessions'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    trainer_id = db.Column(db.Integer, db.ForeignKey('trainers.id'), nullable=False)
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)
    capacity = db.Column(db.Integer, default=20)


# --- הרשמות (Enrollment) ---
class Enrollment(db.Model):
    __tablename__ = 'enrollments'

    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable=False)
    session_id = db.Column(db.Integer, db.ForeignKey('class_sessions.id'), nullable=False)
    registration_time = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='registered')

    # התיקון הקריטי שהיה חסר:
    waitlist_position = db.Column(db.Integer, nullable=True)


# --- מנויים (Subscription) ---
class Subscription(db.Model):
    __tablename__ = 'subscriptions'

    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable=False)
    plan_id = db.Column(db.Integer, db.ForeignKey('plans.id'), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date)
    remaining_entries = db.Column(db.Integer)
    is_active = db.Column(db.Boolean, default=True)


# --- סוגי מנויים (Plans) ---
class Plan(db.Model):
    __tablename__ = 'plans'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    plan_type = db.Column(db.String(50), nullable=False)
    max_entries = db.Column(db.Integer)


# --- כניסות (CheckIn) ---
class CheckIn(db.Model):
    __tablename__ = 'checkins'
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable=False)
    checkin_time = db.Column(db.DateTime, default=datetime.utcnow)


# --- תוכניות אימון (WorkoutPlan) ---
class WorkoutPlan(db.Model):
    __tablename__ = 'workout_plans'
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable=False)
    created_at = db.Column(db.Date, default=datetime.utcnow)
    items = db.relationship('WorkoutItem', backref='plan', lazy=True)


class WorkoutItem(db.Model):
    __tablename__ = 'workout_items'
    id = db.Column(db.Integer, primary_key=True)
    plan_id = db.Column(db.Integer, db.ForeignKey('workout_plans.id'), nullable=False)
    exercise_name = db.Column(db.String(100), nullable=False)
    sets = db.Column(db.Integer)
    reps = db.Column(db.Integer)


# --- תשלומים (Payments) ---
class Payment(db.Model):
    __tablename__ = 'payments'
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    payment_date = db.Column(db.DateTime, default=datetime.utcnow)
    purpose = db.Column(db.String(100))


# --- יומן אימונים (WorkoutLog) ---
class WorkoutLog(db.Model):
    __tablename__ = 'workout_logs'
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable=False)
    plan_id = db.Column(db.Integer, db.ForeignKey('workout_plans.id'))
    date = db.Column(db.DateTime, default=datetime.utcnow)
    notes = db.Column(db.String(255))
    duration_minutes = db.Column(db.Integer)