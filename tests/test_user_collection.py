import unittest

from src.entities.user import User
from src.entities.collection import Collection
from src.entities.anime import Anime

from src.interface_adapters.repositories.in_memory_user_repository import InMemoryUserRepository
from src.interface_adapters.repositories.in_memory_collection_repository import InMemoryCollectionRepository
from src.interface_adapters.repositories.in_memory_anime_repository import InMemoryAnimeRepository
from src.interface_adapters.controllers.user_controller import UserController
from src.interface_adapters.controllers.collection_controller import CollectionController


class TestUserEntity(unittest.TestCase):
    """
    Unit tests for the User domain entity and its business rules.
    """

    def test_create_valid_user(self):
        user = User(username="tanaka", email="tanaka@example.com")
        self.assertEqual(user.username, "tanaka")
        self.assertEqual(user.email, "tanaka@example.com")
        self.assertIsNotNone(user.id)

    def test_rejects_empty_username(self):
        with self.assertRaises(ValueError):
            User(username="")

    def test_rejects_too_short_username(self):
        with self.assertRaises(ValueError):
            User(username="ab")

    def test_rejects_invalid_email(self):
        with self.assertRaises(ValueError):
            User(username="tanaka", email="not-an-email")

    def test_rename_rolls_back_on_invalid_value(self):
        user = User(username="tanaka")
        with self.assertRaises(ValueError):
            user.rename("ab")
        # Username should remain unchanged after the failed rename
        self.assertEqual(user.username, "tanaka")


class TestCollectionEntity(unittest.TestCase):
    """
    Unit tests for the Collection domain entity and its business rules.
    """

    def test_create_valid_collection(self):
        collection = Collection(user_id="user-1", name="Favorites")
        self.assertEqual(collection.name, "Favorites")
        self.assertEqual(collection.anime_ids, [])

    def test_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            Collection(user_id="user-1", name="")

    def test_rejects_missing_user_id(self):
        with self.assertRaises(ValueError):
            Collection(user_id="", name="Favorites")

    def test_add_and_remove_anime(self):
        collection = Collection(user_id="user-1", name="Favorites")
        collection.add_anime("anime-1")
        self.assertIn("anime-1", collection.anime_ids)

        collection.remove_anime("anime-1")
        self.assertNotIn("anime-1", collection.anime_ids)

    def test_rejects_duplicate_anime(self):
        collection = Collection(user_id="user-1", name="Favorites")
        collection.add_anime("anime-1")
        with self.assertRaises(ValueError):
            collection.add_anime("anime-1")

    def test_rejects_removing_absent_anime(self):
        collection = Collection(user_id="user-1", name="Favorites")
        with self.assertRaises(ValueError):
            collection.remove_anime("anime-1")


class TestFullStackFlow(unittest.TestCase):
    """
    Integration-style tests going through Controllers -> Use Cases ->
    Repositories -> Entities, the same path a CLI command or an HTTP
    request would take.
    """

    def setUp(self):
        self.user_repository = InMemoryUserRepository()
        self.collection_repository = InMemoryCollectionRepository()
        self.anime_repository = InMemoryAnimeRepository()

        self.user_controller = UserController(self.user_repository)
        self.collection_controller = CollectionController(
            self.collection_repository, self.user_repository, self.anime_repository
        )

    def test_full_flow_create_user_collection_and_add_anime(self):
        user = self.user_controller.create_user({"username": "tanaka", "email": "tanaka@example.com"})
        collection = self.collection_controller.create_collection({"user_id": user.id, "name": "Favorites"})

        anime = Anime(title="Fullmetal Alchemist: Brotherhood", total_episodes=64)
        self.anime_repository.save(anime)

        updated_collection = self.collection_controller.add_anime_to_collection(collection.id, anime.id)
        self.assertIn(anime.id, updated_collection.anime_ids)

        collections = self.collection_controller.list_user_collections(user.id)
        self.assertEqual(len(collections), 1)
        self.assertEqual(collections[0].id, collection.id)

    def test_create_collection_fails_for_unknown_user(self):
        with self.assertRaises(ValueError):
            self.collection_controller.create_collection({"user_id": "does-not-exist", "name": "Favorites"})

    def test_create_user_fails_on_duplicate_username(self):
        self.user_controller.create_user({"username": "tanaka"})
        with self.assertRaises(ValueError):
            self.user_controller.create_user({"username": "tanaka"})


if __name__ == "__main__":
    unittest.main()
