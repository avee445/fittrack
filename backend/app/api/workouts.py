from flask import Blueprint, request, jsonify
from app.services.workout_service import WorkoutService
from app.schemas.workout_schemas import WorkoutPlanCreateSchema, WorkoutPlanResponseSchema,WorkoutLogResponseSchema,WorkoutLogCreateSchema
from pydantic import ValidationError

workouts_bp = Blueprint('workouts', __name__, url_prefix='/workouts')
service = WorkoutService()


@workouts_bp.route('/', methods=['POST'])
def create_workout_plan():
    data = request.get_json()

    # 1. ולידציה מורכבת (בודקת גם את התוכנית וגם את כל התרגילים בפנים!)
    try:
        validated_data = WorkoutPlanCreateSchema(**data)
    except ValidationError as e:
        return jsonify(e.errors(include_url=False, include_context=False)), 400

    # 2. שליחה ל-Service
    # שימוש ב-model_dump() בגרסאות חדשות של Pydantic, או dict() בישנות
    result, status = service.create_plan(validated_data.dict())

    if status != 201:
        return jsonify(result), status

    # 3. החזרת התשובה
    return jsonify(WorkoutPlanResponseSchema.from_orm(result).dict()), 201


@workouts_bp.route('/member/<int:member_id>', methods=['GET'])
def get_plans_for_member(member_id):
    plans = service.get_member_plans(member_id)
    response = [WorkoutPlanResponseSchema.from_orm(p).dict() for p in plans]
    return jsonify(response), 200

# --- נתיבים חדשים לביצוע ומעקב ---

@workouts_bp.route('/log', methods=['POST'])
def log_workout():
    """דיווח על ביצוע אימון (Log)"""
    data = request.get_json()
    try:
        validated_data = WorkoutLogCreateSchema(**data)
    except ValidationError as e:
        return jsonify(e.errors()), 400

    result, status = service.log_performance(validated_data.dict())
    if status != 201:
        return jsonify(result), status
    return jsonify(WorkoutLogResponseSchema.from_orm(result).dict()), 201

@workouts_bp.route('/history/<int:member_id>', methods=['GET'])
def get_history(member_id):
    """צפייה בהיסטוריית אימונים"""
    logs, status = service.get_member_history(member_id)
    return jsonify([WorkoutLogResponseSchema.from_orm(log).dict() for log in logs]), status