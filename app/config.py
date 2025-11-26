import os
from dotenv import load_dotenv

load_dotenv()

def Config():
    return {
        "SECRET_KEY": os.getenv("SECRET_KEY", "dev-secret"),
        "MONGO_URI": os.getenv("MONGO_URI", "mongodb://localhost:27017/flask_app"),
        "JWT_SECRET": os.getenv("JWT_SECRET", "jwt-secret"),
        "JWT_REFRESH_SECRET": os.getenv("JWT_REFRESH_SECRET", "jwt-refresh-secret"),
        "JWT_ALGORITHM": "HS256",
        "ACCESS_TOKEN_EXPIRES": int(os.getenv("ACCESS_TOKEN_EXPIRES", 3600)),
        "REFRESH_TOKEN_EXPIRES": int(os.getenv("REFRESH_TOKEN_EXPIRES", 604800)),
        "RATELIMIT_DEFAULT": os.getenv("RATELIMIT_DEFAULT", "200 per day;50 per hour"),
        "RATELIMIT_HEADERS_ENABLED": True,
        "TESTING": False,
    }
