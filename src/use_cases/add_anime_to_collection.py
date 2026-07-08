from src.entities.collection import Collection
from src.use_cases.interfaces.collection_repository import CollectionRepository
from src.use_cases.interfaces.anime_repository import AnimeRepository


class AddAnimeToCollectionUseCase:
  

    def __init__(self, collection_repository: CollectionRepository, anime_repository: AnimeRepository):
        self.collection_repository = collection_repository
        self.anime_repository = anime_repository

    def execute(self, collection_id: str, anime_title: str, password: str) -> Collection:
        collection = self.collection_repository.get_by_id(collection_id)
        if not collection:
            raise ValueError(f"Collection with ID '{collection_id}' not found.")

        if password is None:
            raise ValueError("Password is required.")

        # In a real application, you would need to authenticate the user and get their ID
        # For now, we'll assume the password is associated with the collection's owner
        # This is a simplified approach and not secure for production use

        anime = self.anime_repository.get_by_title(anime_title)
        if not anime:
            raise ValueError(f"Anime with title '{anime_title}' not found.")

        # The entity itself enforces "no duplicates" (see Collection.add_anime)
        collection.add_anime(anime.id)
        self.collection_repository.save(collection)
        return collection
