from typing import Dict, List, Optional
from src.entities.collection import Collection
from src.use_cases.interfaces.collection_repository import CollectionRepository


class InMemoryCollectionRepository(CollectionRepository):
    """
    Interface Adapter: InMemoryCollectionRepository
    Implements CollectionRepository storing entities in memory.
    """

    def __init__(self):
        self._collections: Dict[str, Collection] = {}

    def save(self, collection: Collection) -> None:
        self._collections[collection.id] = collection

    def get_by_id(self, collection_id: str) -> Optional[Collection]:
        return self._collections.get(collection_id)

    def get_by_name(self, name: str) -> Optional[Collection]:
        for collection in self._collections.values():
            if collection.name == name:
                return collection
        return None

    def list_by_user(self, user_id: str) -> List[Collection]:
        return [c for c in self._collections.values() if c.user_id == user_id]

    def delete(self, collection_id: str) -> None:
        if collection_id in self._collections:
            del self._collections[collection_id]
