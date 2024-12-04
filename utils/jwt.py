import jwt
from datetime import datetime, timedelta

SECRET_KEY = "secret-key-here"

def create_jwt(payload, expiration_minutes=30):
    try:
        payload['exp'] = datetime.utcnow() + timedelta(minutes=expiration_minutes)
        token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
        return token
    except Exception as e:
        raise Exception(f"Error creating JWT: {e}")

def parse_jwt(token):
    try:
        decoded_payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return decoded_payload
    except jwt.ExpiredSignatureError:
        raise Exception("Token has expired")
    except jwt.InvalidTokenError:
        raise Exception("Invalid token")
