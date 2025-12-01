from flask import Blueprint
from flasgger import swag_from
from app.common.decorators import (
    login_required, role_required,
    super_admin_required, company_owner_required
)
from app.common.user_types import UserTypes
from .user_controller import *
from .user_validators import *
from app.swagger_templates import *

auth_bp = Blueprint("auth", __name__)
user_bp = Blueprint("user", __name__)

@auth_bp.route("/register", methods=["POST"])
@swag_from(AUTH_REGISTER)
def register_route():
    return validate_register(register_controller)()


@auth_bp.route("/login", methods=["POST"])
@swag_from(AUTH_LOGIN)
def login_route():
    return validate_login(login_controller)()


@auth_bp.route("/forgot-password", methods=["POST"])
@swag_from(AUTH_FORGOT_PASSWORD)
def forgot_password_route():
    return validate_forgot_password(forgot_password_controller)()


@auth_bp.route("/reset-password", methods=["POST"])
@swag_from(AUTH_RESET_PASSWORD)
def reset_password_route():
    return validate_reset_password(reset_password_controller)()


@user_bp.route("/me", methods=["GET"])
@login_required
@swag_from(USER_ME)
def me_route():
    return me_controller()


@user_bp.route("/update-profile", methods=["PATCH"])
@login_required
@swag_from(USER_UPDATE_PROFILE)
def update_profile_route():
    return update_profile_controller()


@user_bp.route("/change-password", methods=["POST"])
@login_required
@swag_from(USER_CHANGE_PASSWORD)
def change_password_route():
    return validate_change_password(change_password_controller)()


@user_bp.route("/super-admin-only", methods=["GET"])
@super_admin_required
@swag_from(USER_SUPER_ADMIN_ONLY)
def super_admin_only_route():
    return super_admin_only_controller()


@user_bp.route("/create", methods=["POST"])
@login_required
@role_required(UserTypes.SUPER_ADMIN, UserTypes.COMPANY_OWNER)
@swag_from(USER_CREATE)
def create_user_route():
    return validate_user_creation(create_user_controller)()


@user_bp.route("/list", methods=["GET"])
@login_required
@role_required(UserTypes.SUPER_ADMIN, UserTypes.COMPANY_OWNER)
@swag_from(USER_LIST)
def list_users_route():
    return list_users_controller()


@user_bp.route("/delete/<user_id>", methods=["DELETE"])
@login_required
@role_required(UserTypes.SUPER_ADMIN, UserTypes.COMPANY_OWNER)
@swag_from(USER_DELETE)
def delete_user_route(user_id):
    return delete_user_controller(user_id)
