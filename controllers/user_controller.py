from services.user_service import (
    register_user,
    login_user,
    list_users
)


def register_controller(user):
    return register_user(user.name, user.password)


def login_controller(user):
    return login_user(user.name, user.password)


def users_controller():
    return list_users()