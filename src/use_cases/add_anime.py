from dataclasses import dataclass, field
from typing import List, Optional
from src.entities.anime import Anime
from src.use_cases.interfaces.anime_repository import AnimeRepository

@dataclass
class AddAnimeOutput:
    """Modèle de données sortant pour le cas d'utilisation."""
    id: str
    title: str
    status: str
class AddAnimeUseCase:
    """
    Cas d'utilisation : Ajouter un anime à la collection.
    """
    def __init__(self, repository: AnimeRepository):
        # On injecte l'interface abstraite (le Port), pas une vraie base de données.
        self.repository = repository

    def execute(self,title: str, total_episodes: Optional[int] = None, watched_episodes: int = 0, 
                rating: Optional[float] = None, status: Optional[str] = None) -> AddAnimeOutput:
        # 1. Création de l'entité (les règles métier s'appliquent ici si besoin)
        anime = Anime(
            title= title,
            watched_episodes= watched_episodes,
            total_episodes= total_episodes,
            rating= rating,
            status= status
        )
           
        
        # 2. Persistance de l'entité via le contrat du Repository
        self.repository.save(anime)
        
        # 3. Retour du résultat formaté
        return AddAnimeOutput(
            id=anime.id,
            title=anime.title,
            status=anime.status
        )