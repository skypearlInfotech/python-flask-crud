from flask import request, jsonify, current_app, make_response, g
from app.utils.jwt_utils import create_access_token, create_refresh_token
from app.common.decorators import login_required, roles_required
from app.utils.middlewares.auth_middleware import require_csrf
from app.common.responses import api_success, api_error
from app.common.errors import APIError
from app.common.user_types import UserTypes
from .user_manager import register_user, authenticate_user, update_profile_service, create_user_service, get_users_service, delete_user_service
from .password_manager import change_password_service, forgot_password_service, reset_password_service

def register_controller():
    payload = request.json or {}
    res = register_user(payload)
    return api_success(res, "User registered successfully", 201)

def login_controller():
    payload = request.json or {}

    user = authenticate_user(payload.get("email"), payload.get("password"))
    if not user:
        return api_error("Invalid credentials", 401)

    # Generate JWT Tokens
    token_payload = {"id": str(user.id), "user_type": user.user_type}
    if user.company_id:
        token_payload["company_id"] = str(user.company_id)
    
    access_token = create_access_token(token_payload)
    refresh_token = create_refresh_token({"id": str(user.id)})

    # Build response data
    data = {
        "user": {
            "id": str(user.id),
            "first_name": user.first_name or "",
            "last_name": user.last_name or "",
            "email": user.email,
            "user_type": user.user_type,
            "company_id": str(user.company_id) if user.company_id else None
        },
        "tokens": {
            "access": {
                "token": access_token
            },
            "refresh": {
                "token": refresh_token
            }
        }
    }

    return api_success(data, "User Login successfully", 200)


def me_controller():
    if not g.user:
        return api_error("Unauthorized", 401)
    
    data = {
        "user": {
            "id": g.user.get("id"),
            "first_name": g.user.get("first_name", ""),
            "last_name": g.user.get("last_name", ""),
            "email": g.user.get("email"),
            "user_type": g.user.get("user_type", "user"),
            "company_id": g.user.get("company_id")
        }
    }
    
    return api_success(data, "User Retrieved successfully", 200)

def super_admin_only_controller():
    return api_success({"message": "Super admin access granted"}, "Success", 200)

def admin_only_controller():
    return api_success({"message": "Admin access granted"}, "Success", 200)

def change_password_controller():
    if not g.user:
        return api_error("Unauthorized", 401)
    
    data = request.json or {}
    current_password = data.get("current_password")
    new_password = data.get("new_password")
    
    if not current_password or not new_password:
        return api_error("Current password and new password are required", 400)
    
    try:
        result = change_password_service(g.user["id"], current_password, new_password)
        return api_success(result, "Password changed successfully", 200)
    except APIError as e:
        return api_error(e.message, e.status_code)
    except Exception as e:
        return api_error("Failed to change password", 400)

def forgot_password_controller():
    data = request.json or {}
    email = data.get("email")
    
    if not email:
        return api_error("Email is required", 400)
    
    try:
        result = forgot_password_service(email)
        return api_success(result, "Reset token sent successfully", 200)
    except APIError as e:
        return api_error(e.message, e.status_code)
    except Exception as e:
        return api_error("Failed to process forgot password request", 400)

def reset_password_controller():
    data = request.json or {}
    reset_token = data.get("reset_token")
    new_password = data.get("new_password")
    
    if not reset_token or not new_password:
        return api_error("Reset token and new password are required", 400)
    
    try:
        result = reset_password_service(reset_token, new_password)
        return api_success(result, "Password reset successfully", 200)
    except APIError as e:
        return api_error(e.message, e.status_code)
    except Exception as e:
        return api_error("Failed to reset password", 400)

def update_profile_controller():
    if not g.user:
        return api_error("Unauthorized", 401)
    
    data = request.json or {}
    
    try:
        result = update_profile_service(g.user["id"], data)
        return api_success({"user": result}, "Profile updated successfully", 200)
    except APIError as e:
        return api_error(e.message, e.status_code)
    except Exception as e:
        return api_error("Failed to update profile", 400)

def create_user_controller():
    """Create user - accessible by SUPER_ADMIN and COMPANY_OWNER"""
    if not g.user:
        return api_error("Unauthorized", 401)
    
    data = request.json or {}
    
    try:
        result = create_user_service(g.user, data)
        return api_success({"user": result}, "User created successfully", 201)
    except APIError as e:
        return api_error(e.message, e.status_code)
    except Exception as e:
        return api_error("Failed to create user", 400)

def list_users_controller():
    """List users - SUPER_ADMIN sees all, COMPANY_OWNER sees only their company users"""
    if not g.user:
        return api_error("Unauthorized", 401)
    
    try:
        result = get_users_service(g.user)
        return api_success({"users": result}, "Users retrieved successfully", 200)
    except APIError as e:
        return api_error(e.message, e.status_code)
    except Exception as e:
        return api_error("Failed to retrieve users", 400)

def delete_user_controller(user_id):
    """Delete user - accessible by SUPER_ADMIN and COMPANY_OWNER"""
    if not g.user:
        return api_error("Unauthorized", 401)
    
    try:
        result = delete_user_service(g.user, user_id)
        return api_success(result, "User deleted successfully", 200)
    except APIError as e:
        return api_error(e.message, e.status_code)
    except Exception as e:
        return api_error("Failed to delete user", 400)
