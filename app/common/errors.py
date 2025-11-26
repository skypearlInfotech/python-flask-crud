# from flask import jsonify

# def APIError(message, status_code=400, payload=None):
#     body = {"error": message}
#     if payload:
#         body.update(payload)
#     response = jsonify(body)
#     response.status_code = status_code
#     return response
from flask import jsonify
from pymongo.errors import DuplicateKeyError, PyMongoError
from mongoengine.errors import ValidationError, NotUniqueError

class APIError(Exception):
    def __init__(self, message, status_code=400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


def register_error_handlers(app):

    @app.errorhandler(DuplicateKeyError)
    def handle_duplicate_key_error(e):
        if "email" in str(e):
            return jsonify({"status": "error", "message": "Email is already taken"}), 400
        return jsonify({"status": "error", "message": "Duplicate entry"}), 400

    @app.errorhandler(NotUniqueError)
    def handle_not_unique_error(e):
        return jsonify({"status": "error", "message": "Email is already taken"}), 400

    @app.errorhandler(ValidationError)
    def handle_validation_error(e):
        return jsonify({"status": "error", "message": "Invalid data provided"}), 400

    @app.errorhandler(PyMongoError)
    def handle_mongo_error(e):
        return jsonify({"status": "error", "message": "Database error"}), 500

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"status": "error", "message": "Route not found"}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({
            "code": 500,
            "message": "Internal server error",
            "success": False,
            "error": True,
            "data": None
        }), 500

    @app.errorhandler(APIError)
    def api_error(e):
        return jsonify({"status": "error", "message": e.message}), e.status_code
