from functools import wraps
from flask import request
from app.common.responses import api_error 

def validate_register(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        data = request.json or {}
        
        if not data.get("email"):
            return api_error("Email is required", 400)
        
        if not data.get("password"):
            return api_error("Password is required", 400)
        
        if len(data.get("password", "")) < 6:
            return api_error("Password must be at least 6 characters", 400)
        
        return f(*args, **kwargs)
    return wrapper

def validate_login(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        data = request.json or {}
        
        if not data.get("email"):
            return api_error("Email is required", 400)
        
        if not data.get("password"):
            return api_error("Password is required", 400)
        
        return f(*args, **kwargs)
    return wrapper

def validate_change_password(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        data = request.json or {}
        
        if not data.get("current_password"):
            return api_error("Current password is required", 400)
        
        if not data.get("new_password"):
            return api_error("New password is required", 400)
        
        if len(data.get("new_password", "")) < 6:
            return api_error("New password must be at least 6 characters", 400)
        
        return f(*args, **kwargs)
    return wrapper

def validate_forgot_password(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        data = request.json or {}
        
        if not data.get("email"):
            return api_error("Email is required", 400)
        
        return f(*args, **kwargs)
    return wrapper

def validate_reset_password(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        data = request.json or {}
        
        if not data.get("reset_token"):
            return api_error("Reset token is required", 400)
        
        if not data.get("new_password"):
            return api_error("New password is required", 400)
        
        if len(data.get("new_password", "")) < 6:
            return api_error("New password must be at least 6 characters", 400)
        
        return f(*args, **kwargs)
    return wrapper

def validate_user_creation(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        data = request.json or {}
        
        # Required fields
        if not data.get("email"):
            return api_error("Email is required", 400)
        if not data.get("password"):
            return api_error("Password is required", 400)
        
        # Email format validation (basic)
        email = data.get("email")
        if "@" not in email or "." not in email:
            return api_error("Invalid email format", 400)
        
        # Password strength (basic)
        password = data.get("password")
        if len(password) < 6:
            return api_error("Password must be at least 6 characters", 400)
        
        return func(*args, **kwargs)
    return wrapper 


def roles_required(allowed_roles):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user = getattr(g, "user", None)

            if not user:
                return api_error("Authentication required", 401)

            user_role = user.get("user_type")

            if user_role not in allowed_roles:
                return api_error("Insufficient permissions", 403)

            return func(*args, **kwargs)
        return wrapper
    return decorator
