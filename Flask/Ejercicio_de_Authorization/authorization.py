from functools import wraps
from flask import request, jsonify
import jwt_manager

def authorization_required(allowed_roles):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            token = request.headers.get("Authorization")

            if token is None or not token.startswith("Bearer "):
                return jsonify(error="Missing or invalid token"), 401

            token = token.split(" ", 1)[1]

            decoded = jwt_manager.decode_token(token, "access")

            if decoded is None:
                return jsonify(error="Invalid token"), 401

            user_role = decoded.get("role")

            if user_role not in allowed_roles:
                return jsonify(error="Access denied"), 403

            return func(*args, **kwargs)

        return wrapper

    return decorator