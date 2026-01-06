import re

# ביטויים רגולריים (Regex) לפי הדרישות
PHONE_REGEX = r"^05\d-?\d{7}$"
ISRAELI_ID_REGEX = r"^\d{9}$"
STRONG_PASSWORD_REGEX = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"

def validate_phone(phone):
    if not re.match(PHONE_REGEX, phone):
        raise ValueError('Invalid Israeli phone number format')
    return phone

def validate_id_number(id_number):
    """בדיקת תקינות תעודת זהות (9 ספרות)"""
    if not re.match(ISRAELI_ID_REGEX, id_number):
        raise ValueError('ID number must be 9 digits')
    # כאן אפשר להוסיף אלגוריתם ביקורת ספרות אם רוצים להגדיל ראש
    return id_number

def validate_password(password):
    """
    מינימום 8 תווים, אות גדולה, אות קטנה, מספר וסימן מיוחד
    """
    if not re.match(STRONG_PASSWORD_REGEX, password):
        raise ValueError('Password must be 8+ chars, include uppercase, lowercase, number, and special char')
    return password