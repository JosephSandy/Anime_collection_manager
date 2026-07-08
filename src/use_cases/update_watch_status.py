from src.entities.anime import Anime
from src.use_cases.interfaces.anime_repository import AnimeRepository

class UpdateWatchStatusUseCase:
    """
    Use Case: Update Watch Status
    Updates the number of episodes watched for an anime and adjusts status.
    Enforces business validation via the Anime entity before persistence.
    """
    def __init__(self, repository: AnimeRepository):
        self.repository = repository
        
    def execute(self, anime_title: str, count: int, is_increment: bool = False) -> Anime:
        anime = self.repository.get_by_title(anime_title)
        if not anime:
            raise ValueError(f"Anime with title '{anime_title}' not found.")
        
        new_watched = anime.watched_episodes + count if is_increment else count
        anime.update_progress(new_watched)
        self.repository.save(anime)
        return anime
