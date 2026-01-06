from pydantic import BaseModel, EmailStr, Field, validator
# הוספנו את validate_password
from app.utils.validators import validate_phone, validate_id_number, validate_password


class MemberCreateSchema(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    phone: str
    id_number: str = Field(..., min_length=9, max_length=9)

    # --- שדה חדש ---
    password: str = Field(..., min_length=8)

    @validator('phone')
    def check_phone(cls, v):
        return validate_phone(v)

    @validator('id_number')
    def check_id(cls, v):
        return validate_id_number(v)

    # --- ולידציה לסיסמה ---
    @validator('password')
    def check_password(cls, v):
        return validate_password(v)


class MemberUpdateSchema(BaseModel):
    full_name: str = None
    email: EmailStr = None
    phone: str = None
    status: str = None
    # בעדכון, הסיסמה היא אופציונלית
    password: str = None

    @validator('phone')
    def check_phone(cls, v):
        if v:
            return validate_phone(v)
        return v


class MemberResponseSchema(BaseModel):
    id: int
    full_name: str
    email: str
    phone: str
    status: str

    # שים לב: אנחנו לא מחזירים את הסיסמה בתשובה (Security Best Practice)

    class Config:
        from_attributes = True