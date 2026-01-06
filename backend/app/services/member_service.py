from app.repositories.member_repo import MemberRepository
from app.models import Member
from app import db


class MemberService:
    def __init__(self):
        self.repo = MemberRepository()

    def create_member(self, data):
        # ... (בדיקות אימייל ות"ז נשארות אותו דבר) ...
        if self.repo.get_by_email(data['email']):
            return {"error": "Email already exists"}, 400

        existing_member = Member.query.filter_by(id_number=data['id_number']).first()
        if existing_member:
            return {"error": "ID number already exists"}, 400

        new_member = Member(
            full_name=data['full_name'],
            email=data['email'],
            phone=data['phone'],
            id_number=data['id_number'],
            password=data['password'],  # <--- הוספנו את זה!
            status='active'
        )
        self.repo.add(new_member)
        return new_member, 201

    def get_member(self, member_id):
        member = self.repo.get_by_id(member_id)
        if not member:
            return {"error": "Member not found"}, 404
        return member, 200

    def get_all_members(self):
        return self.repo.get_all()