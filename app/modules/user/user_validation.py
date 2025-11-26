from pydantic import BaseModel, EmailStr, Field


class RegisterSchema(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)


class LoginSchema(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)


def validate(schema):
    def decorator(fn):
        def wrapper(*args, **kwargs):
            from flask import request
            try:
                validated = schema(**request.json)
                request.validated = validated
            except Exception as e:
                return {"status": "error", "message": str(e)}, 400
            return fn(*args, **kwargs)
        wrapper.__name__ = fn.__name__
        return wrapper
    return decorator


# Export as authValidation
class authValidation:
    register = RegisterSchema
    login = LoginSchema
