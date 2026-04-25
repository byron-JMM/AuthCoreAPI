from database.db import get_user, create_user, get_all_users
from utils.security import create_token
import bcrypt


def register_user(name, password):
    if get_user(name):
        return {"error": "Usuario ya existe"}

    create_user(name, password)
    return {"message": "Usuario creado"}


def login_user(name, password):
    db_user = get_user(name)

    if not db_user:
        return {"error": "Usuario no existe"}

    if not bcrypt.checkpw(password.encode(), db_user[1]):
        return {"error": "Password incorrecta"}
    token = create_token({"user_id": db_user[0], "name": name})

    return {"access_token": token}
    #return {"message": "Login correcto"}


def list_users():
    return get_all_users()