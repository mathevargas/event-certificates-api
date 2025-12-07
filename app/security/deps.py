from fastapi import Header, HTTPException, status
from app.security.jwt_service import validar_token


async def auth_required(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token não enviado"
        )

    token = authorization.replace("Bearer ", "")
    email = validar_token(token)
    return email  # devolve email do usuário autenticado
