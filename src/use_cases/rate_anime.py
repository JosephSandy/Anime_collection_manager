from src.use_cases.interfaces.anime_repository import AnimeRepository

class RateAnimeUseCase:
    """
    Use Case: Rate Anime
    Sets or updates the rating of a specific anime.
    Enforces business validation via the Anime entity before persistence.
    """
    def __init__(self, repository: AnimeRepository):
        self.repository = repository
        
    def execute(self, anime_title: str, rating: float) -> None:
        anime = self.repository.get_by_title(anime_title)
        if not anime:
            raise ValueError(f"Anime with title '{anime_title}' not found.")
        
        # This will trigger business validation inside the entity
        anime.set_rating(rating)
        self.repository.save(anime)
