from src.entities.collection import Collection
from src.use_cases.interfaces.collection_repository import CollectionRepository


class RemoveAnimeFromCollectionUseCase:
    """
    Use Case: Remove Anime from Collection
    Removes an anime (by ID) from an existing collection.
    """

    def __init__(self, collection_repository: CollectionRepository):
        self.collection_repository = collection_repository

    def execute(self, collection_id: str, anime_id: str, password: str) -> Collection:
        collection = self.collection_repository.get_by_id(collection_id)
        if not collection:
            raise ValueError(f"Collection with ID '{collection_id}' not found.")

        if password is None:
            raise ValueError("Password is required.")

        collection.remove_anime(anime_id)
        self.collection_repository.save(collection)
        return collection
