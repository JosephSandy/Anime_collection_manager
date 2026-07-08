from abc import ABC, abstractmethod
from typing import List, Optional
from src.entities.user import User


class UserRepository(ABC):
    """
    Interface for the User repository.
    Defines the contract that any storage mechanism (in-memory, SQL, etc.)
    must fulfill. Use Cases depend on this abstraction, never on a concrete
    implementation.
    """

    @abstractmethod
    def save(self, user: User) -> None:
        """
        Saves or updates a user.
        """
        pass

    @abstractmethod
    def get_by_id(self, user_id: str) -> Optional[User]:
        """
        Retrieves a user by ID. Returns None if not found.
        """
        pass

    @abstractmethod
    def get_by_username(self, username: str) -> Optional[User]:
        """
        Retrieves a user by username. Returns None if not found.
        """
        pass

    @abstractmethod
    def list_all(self) -> List[User]:
        """
        Retrieves all users.
        """
        pass

    @abstractmethod
    def delete(self, user_id: str) -> None:
        """
        Deletes a user by ID.
        """
        pass
