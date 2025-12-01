from functools import wraps
from flask import g
from app.common.responses import api_error
from app.common.user_types import UserTypes
from app.utils.middlewares.auth_middleware import (
    login_required,
    role_required,
    super_admin_required,
    company_owner_required,
    user_required
)

__all__ = [
    "login_required",
    "role_required",
    "super_admin_required",
    "company_owner_required",
    "user_required"
]

def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not getattr(g, "user", None):
            return api_error("Authentication required", 401)
        return func(*args, **kwargs)
    return wrapper

def roles_required(*roles):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user = getattr(g, "user", None)
            if not user:
                return api_error("Authentication required", 401)
            user_type = user.get("user_type")
            if user_type not in roles:
                return api_error("Insufficient permissions", 403)
            return func(*args, **kwargs)
        return wrapper
    return decorator

def super_admin_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        user = getattr(g, "user", None)
        if not user or user.get("user_type") != UserTypes.SUPER_ADMIN:
            return api_error("Super admin access required", 403)
        return func(*args, **kwargs)    
    return wrapper

def company_owner_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        user = getattr(g, "user", None)
        if not user or user.get("user_type") not in [UserTypes.SUPER_ADMIN, UserTypes.COMPANY_OWNER]:
            return api_error("Company owner access required", 403)
        return func(*args, **kwargs)
    return wrapper
