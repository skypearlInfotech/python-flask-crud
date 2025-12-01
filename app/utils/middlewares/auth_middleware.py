from flask import request, g
from functools import wraps
from app.utils.jwt_utils import decode_access_token
from app.modules.user.user_dao import find_user_by_id
from app.common.user_types import UserTypes
from app.common.errors import APIError

def register_middlewares(app):
    @app.before_request
    def attach_user():
        """Attach authenticated user to global context g.user."""
        auth = request.headers.get("Authorization")

        if not auth or not auth.startswith("Bearer "):
            g.user = None
            return

        token = auth.split()[1]
        jwt_data = decode_access_token(token, app.config)

        if not jwt_data:
            g.user = None
            return

        # Accept token containing {id} OR nested {user: {id}}
        user_id = jwt_data.get("id") or \
                  (jwt_data.get("user", {}).get("id")
                   if isinstance(jwt_data.get("user"), dict)
                   else None)

        if not user_id:
            g.user = None
            return

        user = find_user_by_id(user_id)

        if not user:
            g.user = None
            return

        # Attach minimal safe user data
        g.user = {
            "id": str(user.id),
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "user_type": user.user_type,
            "company_id": str(user.company_id) if user.company_id else None
        }

def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not g.user:
            raise APIError("Authentication required", 401)
        return f(*args, **kwargs)
    return wrapper


def role_required(*allowed_roles):
    """Allows multiple user roles."""
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if not g.user:
                raise APIError("Authentication required", 401)

            if g.user.get("user_type") not in allowed_roles:
                raise APIError("Insufficient permissions", 403)

            return f(*args, **kwargs)
        return wrapper
    return decorator


def super_admin_required(f):
    return role_required(UserTypes.SUPER_ADMIN)(f)


def company_owner_required(f):
    return role_required(UserTypes.SUPER_ADMIN, UserTypes.COMPANY_OWNER)(f)


def user_required(f):
    return role_required(UserTypes.USER)(f)

def require_csrf(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not g.user:
            raise APIError("Authentication required", 401)
        if not request.headers.get("X-CSRF-Token"):
            raise APIError("CSRF token required", 403)
        return f(*args, **kwargs)
    return wrapper


# from flask import request, current_app, g
# from functools import wraps
# from app.common.errors import APIError
# from app.utils.jwt_utils import decode_access_token
# from app.modules.user.user_dao import find_user_by_id
# from app.common.user_types import UserTypes, has_permission


# def register_middlewares(app):

#     @app.before_request
#     def attach_user():
#         auth = request.headers.get("Authorization")
#         if auth and auth.startswith("Bearer "):
#             token = auth.split()[1]
#             jwt_data = decode_access_token(token, app.config)
#             if jwt_data:
#                 # Handle nested user structure from JWT
#                 user_id = jwt_data.get("id") or (jwt_data.get("user", {}).get("id") if isinstance(jwt_data.get("user"), dict) else None)
#                 if user_id:
#                     user = find_user_by_id(user_id)
#                     if user:
#                         g.user = {
#                             "id": str(user.id),
#                             "email": user.email,
#                             "first_name": user.first_name,
#                             "last_name": user.last_name,
#                             "user_type": user.user_type,
#                             "company_id": str(user.company_id) if user.company_id else None
#                         }
#                     else:
#                         g.user = None
#                 else:
#                     g.user = None
#             else:
#                 g.user = None
#         else:
#             g.user = None


# def require_csrf(f):
#     return f


# def roles_required(required_user_type):
#     def decorator(f):
#         @wraps(f)
#         def wrapper(*args, **kwargs):
#             if not g.user:
#                 raise APIError("Unauthorized", 401)

#             user_type = g.user.get("user_type")
#             if not has_permission(user_type, required_user_type):
#                 raise APIError("Insufficient permissions", 403)

#             return f(*args, **kwargs)
#         return wrapper
#     return decorator

# def super_admin_required(f):
#     return roles_required(UserTypes.SUPER_ADMIN)(f)

# def company_owner_required(f):
#     return roles_required(UserTypes.COMPANY_OWNER)(f)

# def user_required(f):
#     return roles_required(UserTypes.USER)(f)