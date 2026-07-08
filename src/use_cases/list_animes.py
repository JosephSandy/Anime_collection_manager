from typing import List, Optional
from src.entities.anime import Anime
from src.use_cases.interfaces.anime_repository import AnimeRepository

class ListAnimesUseCase:
    """
    Use Case: List Animes
    Retrieves all anime objects, with optional filtering by watch status.
    """
    def __init__(self, repository: AnimeRepository):
        self.repository = repository
        
    def execute(self, status: Optional[str] = None) -> List[Anime]:
        animes = self.repository.list_all()
        if status:
            valid_statuses = ["Plan to Watch", "Watching", "Completed", "Dropped"]
            if status not in valid_statuses:
                raise ValueError(f"Invalid status filter. Must be one of {valid_statuses}.")
            return [anime for anime in animes if anime.status == status]
        return animes
