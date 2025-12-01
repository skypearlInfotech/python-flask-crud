# Swagger Templates and Responses

# Authentication Templates
AUTH_REGISTER = {
    'tags': ['Authentication'],
    'summary': 'Register a new user',
    'parameters': [{
        'name': 'body',
        'in': 'body',
        'required': True,
        'schema': {
            'type': 'object',
            'properties': {
                'email': {'type': 'string', 'example': 'user@example.com'},
                'password': {'type': 'string', 'example': 'password123'},
                'name': {'type': 'string', 'example': 'John Doe'},
                'user_type': {'type': 'string', 'example': 'user', 'enum': ['user', 'company_owner', 'super_admin']}
            },
            'required': ['email', 'password', 'name']
        }
    }],
    'responses': {
        '201': {'description': 'User registered successfully'},
        '400': {'description': 'Invalid input'},
        '409': {'description': 'User already exists'}
    }
}

AUTH_LOGIN = {
    'tags': ['Authentication'],
    'summary': 'Login user',
    'parameters': [{
        'name': 'body',
        'in': 'body',
        'required': True,
        'schema': {
            'type': 'object',
            'properties': {
                'email': {'type': 'string', 'example': 'user@example.com'},
                'password': {'type': 'string', 'example': 'password123'}
            },
            'required': ['email', 'password']
        }
    }],
    'responses': {
        '200': {
            'description': 'Login successful',
            'schema': {
                'type': 'object',
                'properties': {
                    'access_token': {'type': 'string'},
                    'refresh_token': {'type': 'string'},
                    'user': {
                        'type': 'object',
                        'properties': {
                            'id': {'type': 'string'},
                            'email': {'type': 'string'},
                            'name': {'type': 'string'},
                            'user_type': {'type': 'string'}
                        }
                    }
                }
            }
        },
        '401': {'description': 'Invalid credentials'}
    }
}

AUTH_FORGOT_PASSWORD = {
    'tags': ['Authentication'],
    'summary': 'Request password reset',
    'parameters': [{
        'name': 'body',
        'in': 'body',
        'required': True,
        'schema': {
            'type': 'object',
            'properties': {
                'email': {'type': 'string', 'example': 'user@example.com'}
            },
            'required': ['email']
        }
    }],
    'responses': {
        '200': {'description': 'Password reset email sent'},
        '404': {'description': 'User not found'}
    }
}

AUTH_RESET_PASSWORD = {
    'tags': ['Authentication'],
    'summary': 'Reset password with token',
    'parameters': [{
        'name': 'body',
        'in': 'body',
        'required': True,
        'schema': {
            'type': 'object',
            'properties': {
                'reset_token': {'type': 'string', 'example': 'reset_token_here'},
                'new_password': {'type': 'string', 'example': 'newpassword123'}
            },
            'required': ['reset_token', 'new_password']
        }
    }],
    'responses': {
        '200': {'description': 'Password reset successfully'},
        '400': {'description': 'Invalid or expired token'}
    }
}

# User Management Templates
USER_ME = {
    'tags': ['User'],
    'summary': 'Get current user profile',
    'security': [{'Bearer': []}],
    'responses': {
        '200': {
            'description': 'User profile retrieved successfully',
            'schema': {
                'type': 'object',
                'properties': {
                    'success': {'type': 'boolean', 'example': True},
                    'message': {'type': 'string', 'example': 'User Retrieved successfully'},
                    'data': {
                        'type': 'object',
                        'properties': {
                            'user': {
                                'type': 'object',
                                'properties': {
                                    'id': {'type': 'string'},
                                    'first_name': {'type': 'string'},
                                    'last_name': {'type': 'string'},
                                    'email': {'type': 'string'},
                                    'user_type': {'type': 'string'},
                                    'company_id': {'type': 'string'}
                                }
                            }
                        }
                    }
                }
            }
        },
        '401': {'description': 'Unauthorized'}
    }
}

USER_UPDATE_PROFILE = {
    'tags': ['User'],
    'summary': 'Update user profile',
    'security': [{'Bearer': []}],
    'parameters': [{
        'name': 'body',
        'in': 'body',
        'required': True,
        'schema': {
            'type': 'object',
            'properties': {
                'name': {'type': 'string', 'example': 'Updated Name'},
                'email': {'type': 'string', 'example': 'updated@example.com'}
            }
        }
    }],
    'responses': {
        '200': {'description': 'Profile updated successfully'},
        '400': {'description': 'Invalid input'},
        '401': {'description': 'Unauthorized'}
    }
}

USER_CHANGE_PASSWORD = {
    'tags': ['User'],
    'summary': 'Change user password',
    'security': [{'Bearer': []}],
    'parameters': [{
        'name': 'body',
        'in': 'body',
        'required': True,
        'schema': {
            'type': 'object',
            'properties': {
                'current_password': {'type': 'string', 'example': 'currentpass123'},
                'new_password': {'type': 'string', 'example': 'newpass123'}
            },
            'required': ['current_password', 'new_password']
        }
    }],
    'responses': {
        '200': {'description': 'Password changed successfully'},
        '400': {'description': 'Invalid current password'},
        '401': {'description': 'Unauthorized'}
    }
}

USER_CREATE = {
    'tags': ['User Management'],
    'summary': 'Create new user (Super Admin & Company Owner)',
    'security': [{'Bearer': []}],
    'parameters': [{
        'name': 'body',
        'in': 'body',
        'required': True,
        'schema': {
            'type': 'object',
            'properties': {
                'email': {'type': 'string', 'example': 'newuser@example.com'},
                'password': {'type': 'string', 'example': 'password123'},
                'name': {'type': 'string', 'example': 'New User'},
                'user_type': {'type': 'string', 'example': 'user', 'enum': ['user', 'company_owner']}
            },
            'required': ['email', 'password', 'name', 'user_type']
        }
    }],
    'responses': {
        '201': {'description': 'User created successfully'},
        '400': {'description': 'Invalid input'},
        '401': {'description': 'Unauthorized'},
        '403': {'description': 'Insufficient permissions'}
    }
}

USER_LIST = {
    'tags': ['User Management'],
    'summary': 'List all users (Super Admin & Company Owner)',
    'security': [{'Bearer': []}],
    'responses': {
        '200': {
            'description': 'Users retrieved successfully',
            'schema': {
                'type': 'array',
                'items': {
                    'type': 'object',
                    'properties': {
                        'id': {'type': 'string'},
                        'email': {'type': 'string'},
                        'name': {'type': 'string'},
                        'user_type': {'type': 'string'},
                        'created_at': {'type': 'string'}
                    }
                }
            }
        },
        '401': {'description': 'Unauthorized'},
        '403': {'description': 'Insufficient permissions'}
    }
}

USER_DELETE = {
    'tags': ['User Management'],
    'summary': 'Delete user (Super Admin & Company Owner)',
    'security': [{'Bearer': []}],
    'parameters': [{
        'name': 'user_id',
        'in': 'path',
        'required': True,
        'type': 'string',
        'description': 'User ID to delete'
    }],
    'responses': {
        '200': {'description': 'User deleted successfully'},
        '401': {'description': 'Unauthorized'},
        '403': {'description': 'Insufficient permissions'},
        '404': {'description': 'User not found'}
    }
}

USER_SUPER_ADMIN_ONLY = {
    'tags': ['User Management'],
    'summary': 'Super admin only endpoint',
    'security': [{'Bearer': []}],
    'responses': {
        '200': {'description': 'Super admin access granted'},
        '401': {'description': 'Unauthorized'},
        '403': {'description': 'Insufficient permissions'}
    }
}

# Product Templates
PRODUCT_CREATE = {
    'tags': ['Products'],
    'summary': 'Create a new product',
    'security': [{'Bearer': []}],
    'parameters': [{
        'name': 'body',
        'in': 'body',
        'required': True,
        'schema': {
            'type': 'object',
            'properties': {
                'name': {'type': 'string', 'example': 'Product Name'},
                'description': {'type': 'string', 'example': 'Product description'},
                'price': {'type': 'number', 'example': 99.99},
                'category': {'type': 'string', 'example': 'Electronics'},
                'stock': {'type': 'integer', 'example': 100}
            },
            'required': ['name', 'price']
        }
    }],
    'responses': {
        '201': {'description': 'Product created successfully'},
        '400': {'description': 'Invalid input'},
        '401': {'description': 'Unauthorized'}
    }
}

PRODUCT_LIST = {
    'tags': ['Products'],
    'summary': 'Get all products for current user',
    'security': [{'Bearer': []}],
    'responses': {
        '200': {
            'description': 'Products retrieved successfully',
            'schema': {
                'type': 'array',
                'items': {
                    'type': 'object',
                    'properties': {
                        'id': {'type': 'string'},
                        'name': {'type': 'string'},
                        'description': {'type': 'string'},
                        'price': {'type': 'number'},
                        'category': {'type': 'string'},
                        'stock': {'type': 'integer'},
                        'created_at': {'type': 'string'},
                        'updated_at': {'type': 'string'}
                    }
                }
            }
        },
        '401': {'description': 'Unauthorized'}
    }
}

PRODUCT_GET = {
    'tags': ['Products'],
    'summary': 'Get product by ID',
    'security': [{'Bearer': []}],
    'parameters': [{
        'name': 'product_id',
        'in': 'path',
        'required': True,
        'type': 'string',
        'description': 'Product ID'
    }],
    'responses': {
        '200': {
            'description': 'Product retrieved successfully',
            'schema': {
                'type': 'object',
                'properties': {
                    'id': {'type': 'string'},
                    'name': {'type': 'string'},
                    'description': {'type': 'string'},
                    'price': {'type': 'number'},
                    'category': {'type': 'string'},
                    'stock': {'type': 'integer'},
                    'created_at': {'type': 'string'},
                    'updated_at': {'type': 'string'}
                }
            }
        },
        '401': {'description': 'Unauthorized'},
        '404': {'description': 'Product not found'}
    }
}

PRODUCT_UPDATE = {
    'tags': ['Products'],
    'summary': 'Update product',
    'security': [{'Bearer': []}],
    'parameters': [
        {
            'name': 'product_id',
            'in': 'path',
            'required': True,
            'type': 'string',
            'description': 'Product ID'
        },
        {
            'name': 'body',
            'in': 'body',
            'required': True,
            'schema': {
                'type': 'object',
                'properties': {
                    'name': {'type': 'string', 'example': 'Updated Product Name'},
                    'description': {'type': 'string', 'example': 'Updated description'},
                    'price': {'type': 'number', 'example': 149.99},
                    'category': {'type': 'string', 'example': 'Updated Category'},
                    'stock': {'type': 'integer', 'example': 50}
                }
            }
        }
    ],
    'responses': {
        '200': {'description': 'Product updated successfully'},
        '400': {'description': 'Invalid input'},
        '401': {'description': 'Unauthorized'},
        '404': {'description': 'Product not found'}
    }
}

PRODUCT_DELETE = {
    'tags': ['Products'],
    'summary': 'Delete product',
    'security': [{'Bearer': []}],
    'parameters': [{
        'name': 'product_id',
        'in': 'path',
        'required': True,
        'type': 'string',
        'description': 'Product ID'
    }],
    'responses': {
        '200': {'description': 'Product deleted successfully'},
        '401': {'description': 'Unauthorized'},
        '404': {'description': 'Product not found'}
    }
}