from typing import Dict, List, Any, Optional
from src.entities.collection import Collection
from src.use_cases.create_collection import CreateCollectionUseCase
from src.use_cases.delete_collection import DeleteCollectionUseCase
from src.use_cases.add_anime_to_collection import AddAnimeToCollectionUseCase
from src.use_cases.remove_anime_from_collection import RemoveAnimeFromCollectionUseCase
from src.use_cases.list_user_collections import ListUserCollectionsUseCase
from src.use_cases.interfaces.collection_repository import CollectionRepository
from src.use_cases.interfaces.user_repository import UserRepository
from src.use_cases.interfaces.anime_repository import AnimeRepository

class CollectionController:

    def __init__(self, collection_repository: CollectionRepository, user_repository: UserRepository, anime_repository: AnimeRepository):
        self.collection_repository = collection_repository
        self.user_repository = user_repository
        self.anime_repository = anime_repository
        self.create_collection_use_case = CreateCollectionUseCase(collection_repository, user_repository)
        self.add_anime_use_case = AddAnimeToCollectionUseCase(collection_repository, anime_repository)
        self.remove_anime_use_case = RemoveAnimeFromCollectionUseCase(collection_repository)
        self.list_user_collections_use_case = ListUserCollectionsUseCase(collection_repository, user_repository)
        self.delete_collection_use_case = DeleteCollectionUseCase(collection_repository)

    def create_collection(self, username: str, name: Optional[str] = None, password: Optional[str] = None) -> Collection:
        return self.create_collection_by_username(username=username, name=name, password=password)

    def create_collection_by_username(self, username: str, name: Optional[str],  password: Optional[str]) -> Collection:
        if not name:
            raise ValueError("Missing name.")
        if not password:
            raise ValueError("You need your password.")
        return self.create_collection_use_case.execute(username=username, name=name, password=password)

    def add_anime_to_collection(self, collection_name: str, anime_title: str, password: str) -> Collection:
        if not collection_name:
            raise ValueError("Missing collection name.")
        if not anime_title:
            raise ValueError("Missing anime title.")
        if not password:
            raise ValueError("You need your password.")

        collection = self.collection_repository.get_by_name(collection_name)
        if not collection:
            raise ValueError(f"Collection '{collection_name}' not found.")

        anime = self.anime_repository.get_by_id(anime_title)
        if not anime:
            anime = self.anime_repository.get_by_title(anime_title)
            if not anime:
                raise ValueError(f"Anime '{anime_title}' not found.")

        return self.add_anime_use_case.execute(collection.id, anime.id, password)

    def remove_anime_from_collection(self, collection_name: str, anime_title: str, password: str) -> Collection:
        if not collection_name:
            raise ValueError("Missing collection name.")
        if not anime_title:
            raise ValueError("Missing anime title.")
        if not password:
            raise ValueError("You need your password.")

        collection = self.collection_repository.get_by_name(collection_name)
        if not collection:
            raise ValueError(f"Collection '{collection_name}' not found.")

        anime = self.anime_repository.get_by_id(anime_title)
        if not anime:
            anime = self.anime_repository.get_by_title(anime_title)
            if not anime:
                raise ValueError(f"Anime '{anime_title}' not found.")

        return self.remove_anime_use_case.execute(collection.id, anime.id, password)
    def list_user_collections(self, username: str, password: str) -> List[Collection]:
        if not username:
            raise ValueError("Missing username.")
        if not password:
            raise ValueError("You need your password.")
        user = self.user_repository.get_by_username(username)
        if not user:
            raise ValueError(f"User '{username}' not found.")
        return self.list_user_collections_use_case.execute(user.id, password)

    def delete_collection(self, collection_name: str, password: str) -> None:
        if not collection_name:
            raise ValueError("Missing collection name.")
        if not password:
            raise ValueError("You need your password.")
        collection = self.collection_repository.get_by_name(collection_name)
        if not collection:
            raise ValueError(f"Collection '{collection_name}' not found.")
        self.delete_collection_use_case.execute(collection.id)