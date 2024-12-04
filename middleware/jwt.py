import jwt
from django.utils.deprecation import MiddlewareMixin
from django.conf import settings
from utils.jwt import parse_jwt  # Gunakan fungsi parsing JWT Anda

class JWTMiddleware(MiddlewareMixin):
    def process_request(self, request):
        # Ambil header Authorization
        auth_header = request.headers.get('Authorization', None)

        # Jika header Authorization tidak ada, lewati proses
        if not auth_header:
            request.jwt_payload = None
            return

        # Validasi format header Authorization
        if not auth_header.startswith("Bearer "):
            request.jwt_payload = None
            request.jwt_error = "Invalid Authorization header format. Expected 'Bearer <token>'."
            return

        # Ekstrak token dari header
        token = auth_header.split("Bearer ")[1]

        try:
            # Parsing JWT untuk mendapatkan payload
            payload = parse_jwt(token)
            request.jwt_payload = payload
            request.jwt_error = None
        except jwt.ExpiredSignatureError:
            request.jwt_payload = None
            request.jwt_error = "Token has expired."
        except jwt.InvalidTokenError:
            request.jwt_payload = None
            request.jwt_error = "Invalid token."
