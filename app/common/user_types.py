user_roles = {
    "SUPER_ADMIN": "super_admin",
    "COMPANY_OWNER": "company_owner",
    "USER": "user"
}

class UserTypes:
    SUPER_ADMIN = user_roles["SUPER_ADMIN"]
    COMPANY_OWNER = user_roles["COMPANY_OWNER"]
    USER = user_roles["USER"]

# Role hierarchy - higher roles can access lower role endpoints
ROLE_HIERARCHY = {
    UserTypes.SUPER_ADMIN: [UserTypes.SUPER_ADMIN, UserTypes.COMPANY_OWNER, UserTypes.USER],
    UserTypes.COMPANY_OWNER: [UserTypes.COMPANY_OWNER, UserTypes.USER],
    UserTypes.USER: [UserTypes.USER]
}

def has_permission(user_type, required_type):
    """Check if user_type has permission to access required_type endpoint"""
    return required_type in ROLE_HIERARCHY.get(user_type, [])