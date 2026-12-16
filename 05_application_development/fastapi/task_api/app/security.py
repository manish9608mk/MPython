"""Argon2 password hashing and short-lived, signed JWTs.

JWT contents are encoded, not encrypted. Use only minimal claims.
A fixed algorithm and explicit issuer/audience prevent accepting tokens
from an unintended context. No default signing secret is provided.
"""
from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash

passwords = PasswordHash.recommended()
ISSUER = "mpython-task-lab"
AUDIENCE = "mpython-task-api"

def issue_token(user_id, secret):
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub":str(user_id), "iss":ISSUER, "aud":AUDIENCE,
                       "iat":now, "exp":now+timedelta(minutes=15)},
                      secret, algorithm="HS256")

def token_subject(token, secret):
    claims = jwt.decode(token, secret, algorithms=["HS256"], issuer=ISSUER,
                        audience=AUDIENCE,
                        options={"require":["sub","iss","aud","iat","exp"]})
    value = claims["sub"]
    if not isinstance(value,str) or not value.isascii() or not value.isdecimal() or len(value)>18:
        raise jwt.InvalidTokenError("Invalid subject")
    return int(value)
