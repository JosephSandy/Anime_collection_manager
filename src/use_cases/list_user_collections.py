from typing import List
from src.entities.collection import Collection
from src.use_cases.interfaces.collection_repository import CollectionRepository
from src.use_cases.interfaces.user_repository import UserRepository


class ListUserCollectionsUseCase:
    """
    Use Case: List User Collections
    Retrieves every collection belonging to a given user.
    """

    def __init__(self, collection_repository: CollectionRepository, user_repository: UserRepository):
        self.collection_repository = collection_repository
        self.user_repository = user_repository

    def execute(self, user_id: str, password: str) -> List[Collection]:
        user = self.user_repository.get_by_id(user_id)
        if not user:
            raise ValueError(f"User with ID '{user_id}' not found.")
        if user.password != password:
            raise ValueError("Incorrect password.")
        return self.collection_repository.list_by_user(user_id)
