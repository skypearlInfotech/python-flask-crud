from functools import wraps
from flask import g
from app.common.responses import api_error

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
            user_roles = user.get("roles", [])
            if not any(r in user_roles for r in roles):
                return api_error("Insufficient role", 403)
            return func(*args, **kwargs)
        return wrapper
    return decorator
