from abc import ABC, abstractmethod
from typing import List, Optional
from src.entities.collection import Collection


class CollectionRepository(ABC):
    """
    Interface for the Collection repository.
    Defines the contract that any storage mechanism must fulfill.
    """

    @abstractmethod
    def save(self, collection: Collection) -> None:
        """
        Saves or updates a collection.
        """
        pass

    @abstractmethod
    def get_by_id(self, collection_id: str) -> Optional[Collection]:
        """
        Retrieves a collection by ID. Returns None if not found.
        """
        pass

    @abstractmethod
    def get_by_name(self, name: str) -> Optional[Collection]:
        """
        Retrieves a collection by its name. Returns None if not found.
        Used only to resolve a human-friendly name to an ID; all
        save/delete operations should then use that ID.
        """
        pass

    @abstractmethod
    def list_by_user(self, user_id: str) -> List[Collection]:
        """
        Retrieves all collections belonging to a given user.
        """
        pass

    @abstractmethod
    def delete(self, collection_id: str) -> None:
        """
        Deletes a collection by ID.
        """
        pass
