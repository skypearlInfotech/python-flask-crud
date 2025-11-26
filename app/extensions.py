from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_cors import CORS
from mongoengine import connect

# FIX: explicitly use memory backend → removes warning
limiter = Limiter(
    key_func=get_remote_address,
    storage_uri="memory://"
)

cors = CORS()
def init_mongo(app):
    cfg = app.config
    uri = cfg.get("MONGO_URI") or cfg.get("MONGODB_SETTINGS", {}).get("host")
    if not uri:
        raise RuntimeError("MONGO_URI not configured. Set MONGO_URI env var")

    connect(host=uri)

    print("✅ MongoDB connection successful ")
