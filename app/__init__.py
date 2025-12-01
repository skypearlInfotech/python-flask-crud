from flask import Flask
from .config import Config
from .extensions import init_mongo, limiter, cors
from app.utils.middlewares.auth_middleware import register_middlewares, super_admin_required,  company_owner_required, user_required
from app.common.errors import register_error_handlers
from flasgger import Swagger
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
    
    swagger_config = {
        "headers": [],
        "specs": [
            {
                "endpoint": "apispec",
                "route": "/apispec.json",
                "rule_filter": lambda rule: True,
                "model_filter": lambda tag: True,
            }
        ],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/docs/"
    }
    swagger_template = {
        "swagger": "2.0",
        "info": {
            "title": "API Docs",
            "description": "API documentation for Flask MongoDB REST API",
            "version": "1.0.0"
        },
        "uiversion": 3,     
        "securityDefinitions": {
            "Bearer": {
                "type": "apiKey",
                "name": "Authorization",
                "in": "header",
                "description": "Add: Bearer <your-token>"  
            }
        },
        "security": [
            {
                "Bearer": []
            }
        ]
    }

    Swagger(app, config=swagger_config, template=swagger_template)
    

    register_middlewares(app)
    register_error_handlers(app)

    super_admin_required(app)
    company_owner_required(app)
    user_required(app)
    

    from app.modules.user.user_route import user_bp, auth_bp
    from app.modules.product.product_route import product_bp
    
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(user_bp, url_prefix="/api/users")
    app.register_blueprint(product_bp, url_prefix="/api/products")


    @app.route("/", methods=["GET"])
    def home():
        """
        Health check endpoint
        ---
        tags:
          - Health
        summary: Check if the server is running
        responses:
          200:
            description: Server is running
            schema:
              type: object
              properties:
                status:
                  type: string
                  example: ok
                message:
                  type: string
                  example: 🚀 Flask Server Running
        """
        return {"status": "ok", "message": "🚀 Flask Server Running"}, 200

    print("Swagger UI available at: http://localhost:5000/docs/")
    
    return app
