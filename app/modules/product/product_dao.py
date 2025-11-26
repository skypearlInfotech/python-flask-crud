from .product_model import Product
from app.common.errors import APIError
from bson import ObjectId

def create_product(data):
    product = Product(**data)
    product.save()
    return product

def get_products_by_user(user_id):
    return Product.objects(user_id=user_id, is_deleted=False)

def get_product_by_id(product_id, user_id):
    return Product.objects(id=product_id, user_id=user_id, is_deleted=False).first()

def update_product(product_id, user_id, data):
    product = get_product_by_id(product_id, user_id)
    if not product:
        raise APIError("Product not found", 404)
    
    for key, value in data.items():
        if hasattr(product, key):
            setattr(product, key, value)
    
    product.save()
    return product

def delete_product(product_id, user_id):
    product = get_product_by_id(product_id, user_id)
    if not product:
        raise APIError("Product not found", 404)
    
    product.is_deleted = True
    product.save()
    return product