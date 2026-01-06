from flask import Blueprint, request, jsonify
from app.services.subscription_service import SubscriptionService
from app.schemas.subscription_schemas import SubscriptionCreateSchema, SubscriptionResponseSchema
from pydantic import ValidationError
# --- הוספנו את השורה הזו כדי שנוכל לעבוד עם המודלים וה-DB בפונקציית הביטול ---
from app.models import Subscription, db

subscriptions_bp = Blueprint('subscriptions', __name__, url_prefix='/subscriptions')
service = SubscriptionService()


@subscriptions_bp.route('/', methods=['POST'])
def create_subscription():
    """
    הקצאת מנוי חדש למתאמן (לפי סעיף 162)
    """
    data = request.get_json()

    try:
        validated_data = SubscriptionCreateSchema(**data)
    except ValidationError as e:
        return jsonify(e.errors(include_url=False, include_context=False)), 400

    result, status = service.create_subscription(validated_data.dict())

    if status != 201:
        return jsonify(result), status

    return jsonify(SubscriptionResponseSchema.from_orm(result).dict()), 201


# --- החלק החדש: ביטול מנוי (Stage 2) ---
@subscriptions_bp.route('/<int:sub_id>/cancel', methods=['POST'])
def cancel_subscription(sub_id):
    """ביטול מנוי"""
    # 1. שליפת המנוי או החזרת שגיאה 404 אם לא נמצא
    sub = Subscription.query.get_or_404(sub_id)

    # 2. עדכון הסטטוס ללא פעיל
    sub.is_active = False

    try:
        db.session.commit()
        return jsonify({"message": "המנוי בוטל בהצלחה"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "שגיאה בביטול המנוי"}), 500