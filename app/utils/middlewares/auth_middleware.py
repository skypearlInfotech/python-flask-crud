from flask import request, current_app, g
from functools import wraps
from app.common.errors import APIError
from app.utils.jwt_utils import decode_access_token
from app.modules.user.user_dao import find_user_by_id
# from itsdangerous import URLSafeSerializer, BadSignature
# import secrets


def register_middlewares(app):

    @app.before_request
    def attach_user():
        auth = request.headers.get("Authorization")
        if auth and auth.startswith("Bearer "):
            token = auth.split()[1]
            jwt_data = decode_access_token(token, app.config)
            if jwt_data and jwt_data.get("id"):
                user = find_user_by_id(jwt_data.get("id"))
                if user:
                    g.user = {
                        "id": str(user.id),
                        "email": user.email,
                        "first_name": user.first_name,
                        "last_name": user.last_name,
                        "user_type": user.user_type
                    }
                else:
                    g.user = None
            else:
                g.user = None
        else:
            g.user = None
            
        # CSRF-based authentication (commented out)
        # csrf_token = request.headers.get("X-CSRF-Token")
        # if csrf_token:
        #     try:
        #         s = URLSafeSerializer(app.config["SECRET_KEY"])
        #         data = s.loads(csrf_token)
        #         user_id = data.get("uid")
        #         if user_id and user_id != "anon":
        #             user = find_user_by_id(user_id)
        #             if user:
        #                 g.user = {
        #                     "id": str(user.id),
        #                     "roles": user.roles,
        #                     "email": user.email
        #                 }
        #             else:
        #                 g.user = None
        #         else:
        #             g.user = None
        #     except BadSignature:
        #         g.user = None
        # else:
        #     g.user = None

    # CSRF cookie injection (commented out)
    # @app.after_request
    # def inject_csrf_cookie(response):
    #     if request.endpoint == 'auth.login':
    #         csrf_token = secrets.token_urlsafe(32)
    #         response.set_cookie(
    #             "csrf_token",
    #             csrf_token,
    #             httponly=False,
    #             secure=False,
    #             samesite="Strict"
    #         )
    #     elif not request.cookies.get("csrf_token"):
    #         csrf_token = secrets.token_urlsafe(32)
    #         response.set_cookie(
    #             "csrf_token",
    #             csrf_token,
    #             httponly=False,
    #             secure=False,
    #             samesite="Strict"
    #         )
    #     return response





# CSRF protection (commented out - using JWT instead)
# def require_csrf(f):
#     @wraps(f)
#     def wrapper(*args, **kwargs):
#         if request.method in ("POST", "PUT", "PATCH", "DELETE"):
#             csrf_header = request.headers.get("X-CSRF-Token")
#             csrf_cookie = request.cookies.get("csrf_token")
#             if not csrf_header:
#                 raise APIError("Missing CSRF header", 403)
#             if not csrf_cookie:
#                 raise APIError("Missing CSRF cookie", 403)
#             if csrf_header != csrf_cookie:
#                 raise APIError("Invalid CSRF token", 403)
#         return f(*args, **kwargs)
#     return wrapper

def require_csrf(f):
    return f


def roles_required(user_type):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):

            if not g.user:
                raise APIError("Unauthorized", 401)

            if g.user.get("user_type") != user_type:
                raise APIError("Forbidden", 403)

            return f(*args, **kwargs)
        return wrapper
    return decorator


