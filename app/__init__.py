from flask import Flask
from .config import Config
from .extensions import init_mongo, limiter, cors
from app.utils.middlewares.auth_middleware import register_middlewares
from app.common.errors import register_error_handlers
# from flask_wtf import CSRFProtect

# csrf = CSRFProtect()

def create_app(testing=False):
    app = Flask(__name__)
    # csrf.init_app(app)
    cfg = Config()

    if testing:
        cfg["TESTING"] = True

    app.config.update(cfg)

    # csrf.init_app(app)

    init_mongo(app)
    limiter.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    register_middlewares(app)
    register_error_handlers(app)

    from app.modules.user.user_route import user_bp, auth_bp
    from app.modules.product.product_route import product_bp
    
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(user_bp, url_prefix="/api/users")
    app.register_blueprint(product_bp, url_prefix="/api/products")

    @app.route("/", methods=["GET"])
    def home():
        return {"status": "ok", "message": "🚀 Flask Server Running"}, 200

    return app
