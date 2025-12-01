from flask import Blueprint
from flasgger import swag_from
from .product_controller import (
    create_product_controller,
    get_products_controller,
    get_product_controller,
    update_product_controller,
    delete_product_controller
)
from app.common.decorators import login_required, roles_required
from app.swagger_templates import *

product_bp = Blueprint("product", __name__)

@product_bp.route("/", methods=["POST"])
@swag_from(PRODUCT_CREATE)
def create_product_route():
    return login_required(create_product_controller)()

@product_bp.route("/", methods=["GET"])
@swag_from(PRODUCT_LIST)
def get_products_route():
    return login_required(get_products_controller)()

@product_bp.route("/<product_id>", methods=["GET"])
@swag_from(PRODUCT_GET)
def get_product_route(product_id):
    return login_required(get_product_controller)(product_id)

@product_bp.route("/<product_id>", methods=["PATCH"])
@swag_from(PRODUCT_UPDATE)
def update_product_route(product_id):
    return login_required(update_product_controller)(product_id)

@product_bp.route("/<product_id>", methods=["DELETE"])
@swag_from(PRODUCT_DELETE)
def delete_product_route(product_id):
    return login_required(delete_product_controller)(product_id)