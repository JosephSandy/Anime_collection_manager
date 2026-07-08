from typing import Dict, List, Optional
from src.entities.user import User
from src.use_cases.interfaces.user_repository import UserRepository


class InMemoryUserRepository(UserRepository):
    """
    Interface Adapter: InMemoryUserRepository
    Implements UserRepository storing entities in memory.
    Swap this class for a SQL/NoSQL-backed one without touching use_cases/.
    """

    def __init__(self):
        self._users: Dict[str, User] = {}

    def save(self, user: User) -> None:
        self._users[user.id] = user

    def get_by_id(self, user_id: str) -> Optional[User]:
        return self._users.get(user_id)

    def get_by_username(self, username: str) -> Optional[User]:
        for user in self._users.values():
            if user.username == username:
                return user
        return None

    def list_all(self) -> List[User]:
        return list(self._users.values())

    def delete(self, user_id: str) -> None:
        if user_id in self._users:
            del self._users[user_id]
