import bcrypt
import os

from datetime import datetime, timedelta
from pathlib import Path

from dotenv import load_dotenv
from jose import jwt


BASE_DIR = Path(__file__).resolve().parent.parent  # sube hasta app/
ENV_PATH = BASE_DIR / "config" / ".env"

load_dotenv(dotenv_path=ENV_PATH)

SECRET_KEY = os.getenv('AUTH_KEY')
ALGORITHM = os.getenv('ALGORITHM')


def hash_password(password: str):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())


def verify_password(password: str, hashed: bytes):
    return bcrypt.checkpw(password.encode(), hashed)


def create_token(data: dict, expires_minutes: int = 30):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str):
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])