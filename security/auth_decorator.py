
from functools import wraps
from flask import request


# Valida el token de autenticación recibido.
def is_valid_token(token):
    return token == 'abcd1234'


# Decorador que protege los métodos de los recursos.
def require_token(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        token = request.headers.get('Authorization')

        if not token:
            return {
                'message': 'Unauthorized acces token not found'
            }, 401

        if not is_valid_token(token):
            return {
                'message': 'Unauthorized invalid token'
            }, 401

        return func(*args, **kwargs)

    return wrapper
