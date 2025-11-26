from app.utils.security import hash_password, verify_password
from .user_dao  import create_user, find_user_by_email, find_user_by_id
from app.common.errors import APIError
def validate_register(data):
    if not data.get("email") or not data.get("password"):
        raise APIError("Email & Password required", 400)

def validate_login(data):
    if not data.get("email") or not data.get("password"):
        raise APIError("Email & Password required", 400)
def register_user(data):
    validate_register(data)

    hashed_password = hash_password(data["password"])

    user = create_user({
        "email": data["email"],
        "username": data.get("username"),
        "first_name": data.get("first_name"),
        "last_name": data.get("last_name"),
        "password": hashed_password,
        "user_type": data.get("user_type", "user")
    })

    return {"id": str(user.id), "email": user.email}


def authenticate_user(email, password):
    validate_login({"email": email, "password": password})
    user = find_user_by_email(email)

    if not user:
        return None

    if not verify_password(password, user.password):
        return None

    return user

def update_profile_service(user_id, data):
    user = find_user_by_id(user_id)
    if not user:
        raise APIError("User not found", 404)
    
    # Update allowed fields
    if "first_name" in data:
        user.first_name = data["first_name"]
    if "last_name" in data:
        user.last_name = data["last_name"]
    if "email" in data:
        # Check if email already exists
        existing_user = find_user_by_email(data["email"])
        if existing_user and str(existing_user.id) != user_id:
            raise APIError("Email already exists", 400)
        user.email = data["email"]
    
    user.save()
    return {
        "id": str(user.id),
        "email": user.email,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "user_type": user.user_type
    }
