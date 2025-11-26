from app.utils.security import hash_password, verify_password
from app.utils.jwt_utils import create_access_token
from .user_dao import find_user_by_email, find_user_by_id
from app.common.errors import APIError

def change_password_service(user_id, current_password, new_password):
    user = find_user_by_id(user_id)
    if not user:
        raise APIError("User not found", 404)
    
    if not verify_password(current_password, user.password):
        raise APIError("Current password is incorrect", 400)
    
    hashed_password = hash_password(new_password)
    user.password = hashed_password
    user.save()
    
    return {"message": "Password changed successfully"}

def forgot_password_service(email):
    user = find_user_by_email(email)
    if not user:
        raise APIError("User not found", 404)
    
    # Generate reset token (using JWT with user ID)
    reset_token = create_access_token(
        {"id": str(user.id), "type": "reset"},
        expires_in=900  # 15 minutes
    )
    
    return {
        "message": "Reset token generated",
        "reset_token": reset_token
    }

def reset_password_service(reset_token, new_password):
    from app.utils.jwt_utils import decode_access_token
    from flask import current_app
    
    # Decode reset token
    token_data = decode_access_token(reset_token, current_app.config)
    if not token_data or token_data.get("type") != "reset":
        raise APIError("Invalid or expired reset token", 400)
    
    user = find_user_by_id(token_data.get("id"))
    if not user:
        raise APIError("User not found", 404)
    
    hashed_password = hash_password(new_password)
    user.password = hashed_password
    user.save()
    
    return {"message": "Password reset successfully"}