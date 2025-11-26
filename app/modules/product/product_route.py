from flask import Blueprint
from .product_controller import (
    create_product_controller,
    get_products_controller,
    get_product_controller,
    update_product_controller,
    delete_product_controller
)
from app.common.decorators import login_required

product_bp = Blueprint("product", __name__)

# Create product
product_bp.route("/", methods=["POST"])(login_required(create_product_controller))

# Get all products for user
product_bp.route("/", methods=["GET"])(login_required(get_products_controller))

# Get single product by ID
product_bp.route("/<product_id>", methods=["GET"])(login_required(get_product_controller))

# Update product
product_bp.route("/<product_id>", methods=["PATCH"])(login_required(update_product_controller))

# Delete product
product_bp.route("/<product_id>", methods=["DELETE"])(login_required(delete_product_controller))