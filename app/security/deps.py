from fastapi import Header, HTTPException, status
from app.security.jwt_service import validar_token


async def auth_required(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token não enviado"
        )

    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Formato do token inválido"
        )

    token = authorization.split("Bearer ")[1].strip()
    email = validar_token(token)

    return email
