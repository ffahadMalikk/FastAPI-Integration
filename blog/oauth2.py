
from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from . import token

# The login route is mounted under the `/auth` prefix, so tokenUrl must match.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(user_token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    return token.verify_token(user_token, credentials_exception)
