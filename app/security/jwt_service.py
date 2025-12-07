import jwt
from fastapi import HTTPException, status
from datetime import datetime
from os import getenv

SECRET_KEY = getenv("JWT_SECRET", "super_secret_api_auth_2025_1234567890")  
ALGORITHM = "HS256"


def validar_token(token: str) -> str:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")

        if email is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token sem email"
            )

        return email

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou expirado"
        )
