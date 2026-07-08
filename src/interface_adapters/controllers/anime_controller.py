from typing import List, Optional, Dict, Any
from src.use_cases.interfaces.anime_repository import AnimeRepository
from src.entities.anime import Anime

from src.use_cases.add_anime import AddAnimeUseCase
from src.use_cases.delete_anime import DeleteAnimeUseCase
from src.use_cases.list_animes import ListAnimesUseCase
from src.use_cases.rate_anime import RateAnimeUseCase
from src.use_cases.update_watch_status import UpdateWatchStatusUseCase

class AnimeController:
    """
    Interface Adapter: AnimeController
    Translates input parameters into Use Case invocations and returns suitable structures.
    """
    def __init__(self, repository: AnimeRepository):
        self.repository = repository
        self.add_anime_use_case = AddAnimeUseCase(repository)
        self.delete_anime_use_case = DeleteAnimeUseCase(repository)
        self.list_animes_use_case = ListAnimesUseCase(repository)
        self.rate_anime_use_case = RateAnimeUseCase(repository)
        self.update_watch_status_use_case = UpdateWatchStatusUseCase(repository)
        
    def add_anime(self, data: Dict[str, Any]) -> Anime:
        """
        Processes request to add an anime.
        """
        title = data.get("title")
        total_episodes = data.get("total_episodes")
        
        if title is None:
            raise ValueError("Missing title.")
            
        watched_episodes = data.get("watched_episodes", 0)
        rating = data.get("rating")
        status = data.get("status")
        
        return self.add_anime_use_case.execute(
            title=(title),
            total_episodes=int(total_episodes) if total_episodes is not None else None,
            watched_episodes=int(watched_episodes) if watched_episodes is not None else 0,
            rating=float(rating) if rating is not None else None,
            status=status
        )
        
    def list_animes(self, status: Optional[str] = None) -> List[Anime]:
        """
        Retrieves list of all animes (as Anime objects).
        """
        return self.list_animes_use_case.execute(status=status)
        
    def update_watch_status_by_title(self, anime_title: str, count: int, is_increment: bool = False) -> Anime:
        """
        Updates the watch count.
        """
        return self.update_watch_status_use_case.execute(anime_title, int(count), is_increment)
        
    def rate_anime(self, anime_title: str, rating: float) -> None:
        """
        Rates an anime.
        """
        self.rate_anime_use_case.execute(anime_title, float(rating) if rating is not None else None)
        
    def delete_anime(self, anime_title: str) -> None:
        """
        Deletes an anime.
        """
        self.delete_anime_use_case.execute(anime_title)