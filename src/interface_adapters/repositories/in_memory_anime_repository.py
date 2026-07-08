from typing import List, Optional, Dict
from src.entities.anime import Anime
from src.use_cases.interfaces.anime_repository import AnimeRepository

class InMemoryAnimeRepository(AnimeRepository):
    """
    Interface Adapter: InMemoryAnimeRepository
    Implements AnimeRepository storing entities in memory.
    """
    def __init__(self):
        self._animes: Dict[str, Anime] = {}
        
    def save(self, anime: Anime) -> None:
        self._animes[anime.id] = anime
        
    def get_by_title(self, anime_title: str) -> Optional[Anime]:
        for anime in self._animes.values():
            if anime.title == anime_title:
                return anime
        return None

    def get_by_id(self, anime_id: str) -> Optional[Anime]:
        return self._animes.get(anime_id)
        
    def list_all(self) -> List[Anime]:
        return list(self._animes.values())
        
    def delete(self, anime_id: str) -> None:
        if anime_id in self._animes:
            del self._animes[anime_id]
