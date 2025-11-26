from .product_dao import create_product, get_products_by_user, get_product_by_id, update_product, delete_product
from .product_validation import CreateProductSchema, UpdateProductSchema
from app.common.errors import APIError
from pydantic import ValidationError

def create_product_service(data, user_id):
    try:
        validated_data = CreateProductSchema(**data)
        product_data = {
            "name": validated_data.name,
            "description": validated_data.description,
            "price": validated_data.price,
            "quantity": validated_data.quantity,
            "category": validated_data.category,
            "user_id": user_id
        }
        return create_product(product_data)
    except ValidationError as e:
        raise APIError(str(e.errors()[0]['msg']), 400)

def get_user_products_service(user_id):
    products = get_products_by_user(user_id)
    return [
        {
            "id": str(product.id),
            "name": product.name,
            "description": product.description,
            "price": product.price,
            "quantity": product.quantity,
            "category": product.category,
            "created_at": product.created_at.isoformat(),
            "updated_at": product.updated_at.isoformat()
        }
        for product in products
    ]

def get_single_product_service(product_id, user_id):
    product = get_product_by_id(product_id, user_id)
    if not product:
        raise APIError("Product not found", 404)
    
    return {
        "id": str(product.id),
        "name": product.name,
        "description": product.description,
        "price": product.price,
        "quantity": product.quantity,
        "category": product.category,
        "created_at": product.created_at.isoformat(),
        "updated_at": product.updated_at.isoformat()
    }

def update_product_service(product_id, data, user_id):
    try:
        validated_data = UpdateProductSchema(**data)
        update_data = {k: v for k, v in validated_data.dict().items() if v is not None}
        
        product = update_product(product_id, user_id, update_data)
        return {
            "id": str(product.id),
            "name": product.name,
            "description": product.description,
            "price": product.price,
            "quantity": product.quantity,
            "category": product.category,
            "updated_at": product.updated_at.isoformat()
        }
    except ValidationError as e:
        raise APIError(str(e.errors()[0]['msg']), 400)

def delete_product_service(product_id, user_id):
    delete_product(product_id, user_id)
    return {"message": "Product deleted successfully"}