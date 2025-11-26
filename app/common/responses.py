def api_success(data=None, message="Success", code=200):
    return {
        "code": code,
        "message": message,
        "success": True,
        "error": False,
        "data": data
    }, code

def api_error(message="Error", code=400):
    return {
        "code": code,
        "message": message,
        "success": False,
        "error": True,
        "data": None
    }, code

# Legacy functions for backward compatibility
def success(data=None, message="success", status=200):
    return api_success(data, message, status)

def error(message="error", status=400):
    return api_error(message, status)
