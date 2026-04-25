from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from utils.security import decode_token

auth_scheme = HTTPBearer()

def get_current_user(token=Depends(auth_scheme)):
    try:
        payload = decode_token(token.credentials)
        return payload
    except:
        raise HTTPException(401, "Token inválido")