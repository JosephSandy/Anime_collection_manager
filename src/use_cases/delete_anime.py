from src.use_cases.interfaces.anime_repository import AnimeRepository

class DeleteAnimeUseCase:
    """
    Use Case: Delete Anime
    Removes an anime from the repository by its ID.
    Raises ValueError if the anime does not exist.
    """
    def __init__(self, repository: AnimeRepository):
        self.repository = repository
        
    def execute(self, anime_title: str) -> None:
        anime = self.repository.get_by_title(anime_title)
        if not anime:
            raise ValueError(f"Anime with title '{anime_title}' not found.")
        self.repository.delete(anime.id)
