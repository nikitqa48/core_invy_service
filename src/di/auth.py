from uuid import UUID

import jwt
from dishka import Provider, Scope, provide, from_context
from fastapi import Request
from application.exceptions import TokenExpiredException, TokenInvalidException
from di.config import Config
from domain.entities.permissions import Permissions
from domain.entities.token import TokenPayload


class AuthProvider(Provider):
    scope = Scope.REQUEST
    request = from_context(provides=Request)

    @provide(provides=TokenPayload)
    def provide_token(self, request: Request, config: Config) -> TokenPayload:
        header = request.headers.get("Authorization")
        if not header or not header.startswith("Bearer "):
            raise TokenInvalidException(detail="Отсутствует токен авторизации")

        token = header.removeprefix("Bearer ")

        try:
            payload = jwt.decode(token, config.auth.AUTH_SECRET_KEY, algorithms=["HS256"])
        except jwt.ExpiredSignatureError:
            raise TokenExpiredException(detail="Токен истёк")
        except jwt.InvalidTokenError as e:
            raise TokenInvalidException(detail=f"Невалидный токен: {e}")

        try:
            permissions_data = payload.get("permissions", {})
            return TokenPayload(
                sub=UUID(payload["sub"]),
                org_id=UUID(payload["org_id"]),
                store_id=UUID(payload["store_id"]),
                is_owner=payload.get("is_owner", False),
                permissions=Permissions(**permissions_data),
                first_name=payload.get("first_name", ""),
                last_name=payload.get("last_name", ""),
                iat=payload["iat"],
                exp=payload["exp"],
                jti=payload.get("jti", ""),
            )
        except (KeyError, ValueError, TypeError) as e:
            raise TokenInvalidException(detail=f"Ошибка парсинга токена: {e}")
