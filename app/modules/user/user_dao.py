from .user_model import User
from app.common.errors import APIError
from pymongo.errors import DuplicateKeyError

def create_user(data: dict):
    # Check for existing email
    if find_user_by_email(data.get("email")):
        raise APIError("Email is already taken", 400)
    
    try:
        user = User(**data)
        user.save()
        return user
    except DuplicateKeyError as e:
        if "email" in str(e):
            raise APIError("Email is already taken", 400)
        raise APIError("User creation failed", 400)

def find_user_by_email(email: str):
    return User.objects(email=email, is_deleted=False).first()

def find_user_by_username(username: str):
    return User.objects(username=username, is_deleted=False).first()

def find_user_by_id(uid: str):
    return User.objects(id=uid, is_deleted=False).first()

def soft_delete_user(uid: str):
    return User.objects(id=uid).update_one(is_deleted=True)
    
def validate_register(data):
    if not data.get("email") or not data.get("password"):
        raise ValueError("Email & Password required")

def validate_login(data):
    if not data.get("email") or not data.get("password"):
        raise ValueError("Email & Password required")