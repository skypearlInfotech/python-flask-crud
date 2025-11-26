import bcrypt
from itsdangerous import URLSafeSerializer

def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))

def generate_csrf_token(secret: str, user_id: str = None) -> str:
    s = URLSafeSerializer(secret)
    return s.dumps({"uid": user_id or "anon"})
