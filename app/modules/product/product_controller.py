from flask import request, g
from app.common.responses import api_success, api_error
from app.common.errors import APIError
from .product_manager import (
    create_product_service,
    get_user_products_service,
    get_single_product_service,
    update_product_service,
    delete_product_service
)

def create_product_controller():
    if not g.user:
        return api_error("Unauthorized", 401)
    
    data = request.json or {}
    try:
        product = create_product_service(data, g.user["id"])
        product_data = {
            "id": str(product.id),
            "name": product.name,
            "description": product.description,
            "price": product.price,
            "quantity": product.quantity,
            "category": product.category
        }
        return api_success(product_data, "Product created successfully", 201)
    except APIError as e:
        return api_error(e.message, e.status_code)
    except Exception as e:
        return api_error("Failed to create product", 400)

def get_products_controller():
    if not g.user:
        return api_error("Unauthorized", 401)
    
    try:
        products = get_user_products_service(g.user["id"])
        return api_success({"products": products}, "Products retrieved successfully", 200)
    except Exception as e:
        return api_error("Failed to retrieve products", 400)

def get_product_controller(product_id):
    if not g.user:
        return api_error("Unauthorized", 401)
    
    try:
        product = get_single_product_service(product_id, g.user["id"])
        return api_success({"product": product}, "Product retrieved successfully", 200)
    except APIError as e:
        return api_error(e.message, e.status_code)
    except Exception as e:
        return api_error("Product not found", 404)

def update_product_controller(product_id):
    if not g.user:
        return api_error("Unauthorized", 401)
    
    data = request.json or {}
    try:
        product = update_product_service(product_id, data, g.user["id"])
        return api_success({"product": product}, "Product updated successfully", 200)
    except APIError as e:
        return api_error(e.message, e.status_code)
    except Exception as e:
        return api_error("Failed to update product", 400)

def delete_product_controller(product_id):
    if not g.user:
        return api_error("Unauthorized", 401)
    
    try:
        result = delete_product_service(product_id, g.user["id"])
        return api_success(result, "Product deleted successfully", 200)
    except APIError as e:
        return api_error(e.message, e.status_code)
    except Exception as e:
        return api_error("Failed to delete product", 404)