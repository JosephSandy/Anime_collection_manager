# src/use_cases/delete_collection.py
from src.use_cases.interfaces.collection_repository import CollectionRepository

class DeleteCollectionUseCase: 
    """
    Use Case: Delete Collection
    Removes a collection from the repository by its ID.
    """
    def __init__(self, repository: CollectionRepository):
        self.repository = repository
        
    def execute(self, collection_id: str) -> None:
        collection = self.repository.get_by_id(collection_id)
        if not collection:
            raise ValueError(f"Collection with ID '{collection_id}' not found.")
        self.repository.delete(collection_id)