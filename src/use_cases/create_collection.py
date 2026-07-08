from src.entities.collection import Collection
from src.use_cases.interfaces.collection_repository import CollectionRepository
from src.use_cases.interfaces.user_repository import UserRepository


class CreateCollectionUseCase:
    """
    Use Case: Create Collection
    Creates a new, empty collection for an existing user.
    """

    def __init__(self, collection_repository: CollectionRepository, user_repository: UserRepository):
        # This use case depends on TWO repositories: it needs to check that
        # the owning user actually exists before creating their collection.
        self.collection_repository = collection_repository
        self.user_repository = user_repository

    def execute(self, username: str, name: str, password: str) -> Collection:
        user = self.user_repository.get_by_username(username)
        if not user:
            raise ValueError(f"User with username '{username}' not found.")
        if user.password != password:
            raise ValueError("Incorrect password.")

        # Resolve the human-friendly username to the user's ID once here;
        # the Collection itself is keyed off user_id from this point on.
        collection = Collection(user_id=user.id, name=name)
        self.collection_repository.save(collection)
        return collection
