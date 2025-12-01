from app.utils.security import hash_password, verify_password
from .user_dao  import create_user, find_user_by_email, find_user_by_id, find_users_by_company, find_all_users, delete_user_by_id
from app.common.errors import APIError
from app.common.user_types import UserTypes
from bson import ObjectId

def validate_register(data):
    if not data.get("email") or not data.get("password"):
        raise APIError("Email & Password required", 400)

def validate_login(data):
    if not data.get("email") or not data.get("password"):
        raise APIError("Email & Password required", 400)

def register_user(data):
    validate_register(data)
    
    user_type = data.get("user_type", UserTypes.USER)
    
    hashed_password = hash_password(data["password"])
    
    user_data = {
        "email": data["email"],
        "username": data.get("username"),
        "first_name": data.get("first_name"),
        "last_name": data.get("last_name"),
        "password": hashed_password,
        "user_type": user_type
    }
    
    user = create_user(user_data)
    
    # Set company_id to user's own ID for COMPANY_OWNER
    if user_type == UserTypes.COMPANY_OWNER:
        user.company_id = user.id
        user.save()
    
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

def create_user_service(current_user, data):
    """Create user by SUPER_ADMIN or COMPANY_OWNER"""

    current_user_type = current_user.get("user_type")
    new_user_type = data.get("user_type", UserTypes.USER)
    company_id = None

    # SUPER ADMIN logic
    if current_user_type == UserTypes.SUPER_ADMIN:
        if new_user_type == UserTypes.COMPANY_OWNER and not data.get("company_id"):
            raise APIError("Company ID required for company owner", 400)

        if data.get("company_id"):
            company_id = ObjectId(data["company_id"])

    # COMPANY OWNER logic
    elif current_user_type == UserTypes.COMPANY_OWNER:
        if new_user_type != UserTypes.USER:
            raise APIError("Company owners can only create regular users", 403)

        # Use current user's ID as company_id
        company_id = ObjectId(current_user["id"])

    else:
        raise APIError("Insufficient permissions to create users", 403)

    # Hash password
    hashed_password = hash_password(data["password"])

    user_data = {
        "email": data["email"],
        "username": data.get("username"),
        "first_name": data.get("first_name"),
        "last_name": data.get("last_name"),
        "password": hashed_password,
        "user_type": new_user_type
    }

    if company_id:
        user_data["company_id"] = company_id

    user = create_user(user_data)

    return {
        "id": str(user.id),
        "email": user.email,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "user_type": user.user_type,
        "company_id": str(user.company_id) if user.company_id else None
    }


def get_users_service(current_user):
    """Get users based on current user's role"""
    current_user_type = current_user.get("user_type")
    
    if current_user_type == UserTypes.SUPER_ADMIN:
        # Super admin can see all users except themselves
        all_users = find_all_users()
        users = [user for user in all_users if str(user.id) != current_user.get("id")]
    elif current_user_type == UserTypes.COMPANY_OWNER:
        # Company owner can only see users in their company (use their own ID as company_id)
        company_id = current_user.get("id")
        all_users = find_users_by_company(ObjectId(company_id))
        # Exclude the company owner themselves from the list
        users = [user for user in all_users if str(user.id) != current_user.get("id")]
    else:
        raise APIError("Insufficient permissions to list users", 403)
    
    result = []
    for user in users:
        try:
            user_data = {
                "id": str(user.id),
                "email": user.email or "",
                "first_name": user.first_name or "",
                "last_name": user.last_name or "",
                "user_type": user.user_type or "user",
                "company_id": str(user.company_id) if user.company_id else None,
                "created_at": user.created_at.isoformat() if user.created_at else None
            }
            result.append(user_data)
        except Exception as e:
            print(f"Error processing user: {e}")
            continue
    return result

def delete_user_service(current_user, user_id):
    """Delete user - accessible by SUPER_ADMIN and COMPANY_OWNER, but super admins cannot be deleted"""
    current_user_type = current_user.get("user_type")
    
    # Find the user to be deleted
    target_user = find_user_by_id(user_id)
    if not target_user:
        raise APIError("User not found", 404)
    
    # Prevent super admin deletion
    if target_user.user_type == UserTypes.SUPER_ADMIN:
        raise APIError("Super admin cannot be deleted", 403)
    
    # SUPER_ADMIN can delete any non-super-admin user
    if current_user_type == UserTypes.SUPER_ADMIN:
        delete_user_by_id(user_id)
        return {"message": "User deleted successfully"}
    
    # COMPANY_OWNER can only delete users in their company
    elif current_user_type == UserTypes.COMPANY_OWNER:
        current_user_id = current_user.get("id")
        
        # Check if target user belongs to the same company
        if not target_user.company_id or str(target_user.company_id) != current_user_id:
            raise APIError("You can only delete users in your company", 403)
        
        delete_user_by_id(user_id)
        return {"message": "User deleted successfully"}
    
    else:
        raise APIError("Insufficient permissions to delete users", 403)
