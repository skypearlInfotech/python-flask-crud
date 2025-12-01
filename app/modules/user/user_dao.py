from .user_model import User
from app.common.errors import APIError
from pymongo.errors import DuplicateKeyError
from bson import ObjectId
from app.common.user_types import UserTypes
def find_user_by_email(email):
    return User.objects(email=email).first()

def create_user(data):
    # prevent duplicate emails
    if find_user_by_email(data["email"]):
        raise APIError("Email already exists", 400) 

    user = User(**data)
    user.save()
    return user

def find_users_by_company(company_id):
    return User.objects(company_id=company_id).all()

def find_all_users():
    return User.objects().all()

def get_users_service(current_user):
    current_user_type = current_user.get("user_type")
    
    if current_user_type == UserTypes.SUPER_ADMIN:
        users = find_all_users()
    elif current_user_type == UserTypes.COMPANY_OWNER:
        users = find_users_by_company(ObjectId(current_user["id"]))
    else:
        raise APIError("Insufficient permissions", 403)

    result = []
    for user in users:
        result.append({
            "id": str(user.id),
            "email": user.email or "",
            "first_name": user.first_name or "",
            "last_name": user.last_name or "",
            "user_type": user.user_type,
            "company_id": str(user.company_id) if user.company_id else None,
            "created_at": user.created_at.isoformat() if user.created_at else None
        })

    return result


def find_user_by_email(email: str):
    return User.objects(email=email, is_deleted=False).first()

def find_user_by_username(username: str):
    return User.objects(username=username, is_deleted=False).first()

def find_user_by_id(uid: str):
    return User.objects(id=uid, is_deleted=False).first()

def soft_delete_user(uid: str):
    return User.objects(id=uid).update_one(is_deleted=True)

def delete_user_by_id(uid: str):
    user = find_user_by_id(uid)
    if not user:
        raise APIError("User not found", 404)
    user.delete()
    return True
    
def validate_register(data):
    if not data.get("email") or not data.get("password"):
        raise ValueError("Email & Password required")

def validate_login(data):
    if not data.get("email") or not data.get("password"):
        raise ValueError("Email & Password required")