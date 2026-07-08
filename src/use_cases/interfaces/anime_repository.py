from abc import ABC, abstractmethod
from typing import List, Optional
from src.entities.anime import Anime

class AnimeRepository(ABC):
    """
    Interface for the Anime repository.
    Enforces data access rules without knowing the underlying persistence layer.
    """
    
    @abstractmethod
    def save(self, anime: Anime) -> None:
        """
        Saves or updates an anime in the database.
        """
        pass
        
    @abstractmethod
    def get_by_title(self, anime_title: str) -> Optional[Anime]:
        """
        Retrieves an anime by its title. Returns None if not found.
        """
        pass
        
    @abstractmethod
    def list_all(self) -> List[Anime]:
        """
        Retrieves all anime stored in the system.
        """
        pass
        
    @abstractmethod
    def delete(self, anime_id: str) -> None:
        """
        Deletes an anime from the system by its ID.
        Callers that only have a title should resolve it to an ID via
        get_by_title first, then delete by that ID.
        """
        pass
