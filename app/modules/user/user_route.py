from flask import Blueprint
from .user_controller import (
    register_controller, login_controller, me_controller,
    change_password_controller, forgot_password_controller, reset_password_controller,
    update_profile_controller
)
from app.utils.middlewares.auth_middleware import require_csrf
from app.common.decorators import login_required, roles_required
from app.modules.user.user_validation import validate, authValidation

auth_bp = Blueprint("auth", __name__)
user_bp = Blueprint("user", __name__)

auth_bp.route("/register", methods=["POST"])(register_controller)
auth_bp.route("/login", methods=["POST"])(login_controller)
auth_bp.route("/forgot-password", methods=["POST"])(forgot_password_controller)
auth_bp.route("/reset-password", methods=["POST"])(reset_password_controller)

user_bp.route("/me", methods=["GET"])(login_required(me_controller))
user_bp.route("/update-profile", methods=["PATCH"])(login_required(update_profile_controller))
user_bp.route("/change-password", methods=["POST"])(login_required(change_password_controller))
user_bp.route("/admin-only", methods=["GET"])(login_required(roles_required("admin")(lambda: {"ok": True})))
