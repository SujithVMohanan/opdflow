from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from .config import get_settings

settings = get_settings()


def create_token(
        user_id: str, 
        email: str = "", 
        phone: str = "", 
        role: str = "patient"
        ) -> str:
    
    return jwt.encode(
        {
        "sub"   : user_id,
        "email" : email,
        "phone" : phone,
        "role"  : role,
        "exp"   : datetime.now(timezone.utc) + timedelta(
                        minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES
                    )
         }, 
         settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)


def decode_token(token: str) -> dict:
    
    try:
        return jwt.decode(
                        token, 
                        settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM]
                        )
    
    except JWTError as exc:
        raise ValueError("Invalid or expired token") from exc