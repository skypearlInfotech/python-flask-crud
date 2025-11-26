import datetime
import jwt
from flask import current_app


def create_access_token(data, expires_in=3600):
    payload = {
        "user": data,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(seconds=expires_in)
    }
    return jwt.encode(payload, current_app.config['JWT_SECRET'], algorithm="HS256")


def create_refresh_token(data, expires_in=60 * 60 * 24 * 7):
    payload = {
        "user": data,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(seconds=expires_in)
    }
    return jwt.encode(payload, current_app.config['JWT_REFRESH_SECRET'], algorithm="HS256")


def decode_access_token(token, config):
    try:
        payload = jwt.decode(
            token,
            config["JWT_SECRET"],
            algorithms=["HS256"]
        )
        return payload.get("user")
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

