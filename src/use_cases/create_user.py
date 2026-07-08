from src.entities.user import User
from src.use_cases.interfaces.user_repository import UserRepository


class CreateUserUseCase:
    """
    Use Case: Create User
    Registers a new user, ensuring the username is not already taken.
    """

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def execute(self, username: str, email: str = None, password: str = None) -> User:
        # Application-level rule: usernames must be unique.
        # (This is checked here, not in the User entity, because it requires
        # looking at *other* users — something a single entity can't know.)
        if self.repository.get_by_username(username) is not None:
            raise ValueError(f"Username '{username}' is already taken.")

        # Entity-level rules (non-empty, min length, email format) are
        # enforced inside User itself.
        user = User(username=username, email=email, password=password)
        self.repository.save(user)
        return user
