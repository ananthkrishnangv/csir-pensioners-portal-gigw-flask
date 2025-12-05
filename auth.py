
import jwt
from datetime import datetime, timedelta
from flask import request, jsonify
from functools import wraps
from passlib.hash import pbkdf2_sha256
from config import Config

def make_password_hash(p):
    return pbkdf2_sha256.hash(p)

def verify_password(p, h):
    return pbkdf2_sha256.verify(p, h)

def issue_token(user):
    payload = {
        "iss": Config.JWT_ISSUER,
        "aud": Config.JWT_AUDIENCE,
        "sub": user.username,
        "role": user.role,
        "iat": int(datetime.utcnow().timestamp()),
        "exp": int((datetime.utcnow() + timedelta(minutes=Config.JWT_EXP_MINUTES)).timestamp()),
    }
    return jwt.encode(payload, Config.SECRET_KEY, algorithm="HS256")

def jwt_required(roles=None):
    roles = roles or []
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            auth = request.headers.get("Authorization", "")
            if not auth.startswith("Bearer "):
                return jsonify({"error": "Missing Bearer token"}), 401
            token = auth.split(" ", 1)[1]
            try:
                claims = jwt.decode(token, Config.SECRET_KEY, algorithms=["HS256"], audience=Config.JWT_AUDIENCE, issuer=Config.JWT_ISSUER)
            except Exception as e:
                return jsonify({"error": "Invalid token", "detail": str(e)}), 401
            if roles and claims.get("role") not in roles:
                return jsonify({"error": "Forbidden"}), 403
            request.jwt_claims = claims
            return fn(*args, **kwargs)
        return wrapper
    return decorator
