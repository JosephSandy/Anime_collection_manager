from typing import Any, Dict
from src.entities.user import User
from src.use_cases.interfaces.user_repository import UserRepository
from src.use_cases.create_user import CreateUserUseCase


class UserController:
    """
    Interface Adapter: UserController
    Translates raw input (dict from CLI/HTTP) into Use Case invocations.
    """

    def __init__(self, repository: UserRepository):
        self.repository = repository
        self.create_user_use_case = CreateUserUseCase(repository)

    def create_user(self, data: Dict[str, Any]) -> User:
        username = data.get("username")
        email = data.get("email")
        password = data.get("password")  
        if username is None:
            raise ValueError("Missing username.")

        return self.create_user_use_case.execute(username=username, email=email, password=password)

    