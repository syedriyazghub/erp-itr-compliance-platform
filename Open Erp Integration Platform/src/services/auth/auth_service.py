import jwt
from datetime import datetime, timedelta
from src.config.settings import settings

class AuthService:
    def login(self, username: str, password: str):
        # TODO: validate against Mongo collection later
        if username == "admin" and password == "admin":
            payload = {
                "sub": username,
                "exp": datetime.utcnow() + timedelta(hours=1),
            }
            return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)
        raise Exception("Invalid credentials")

    def verify_token(self, token: str):
        try:
            decoded = jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
            return {"valid": True, "user": decoded["sub"]}
        except jwt.ExpiredSignatureError:
            return {"valid": False, "error": "Token expired"}
        except Exception:
            return {"valid": False, "error": "Invalid token"}
