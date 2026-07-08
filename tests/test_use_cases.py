import unittest
from src.interface_adapters.repositories.in_memory_anime_repository import InMemoryAnimeRepository
from src.use_cases.add_anime import AddAnimeUseCase
from src.use_cases.delete_anime import DeleteAnimeUseCase
from src.use_cases.list_animes import ListAnimesUseCase
from src.use_cases.rate_anime import RateAnimeUseCase
from src.use_cases.update_watch_status import UpdateWatchStatusUseCase

class TestUseCases(unittest.TestCase):
    """
    Unit tests for the application Use Cases using InMemoryAnimeRepository.
    """
    def setUp(self):
        self.repository = InMemoryAnimeRepository()
        self.add_use_case = AddAnimeUseCase(self.repository)
        self.delete_use_case = DeleteAnimeUseCase(self.repository)
        self.list_use_case = ListAnimesUseCase(self.repository)
        self.rate_use_case = RateAnimeUseCase(self.repository)
        self.update_watch_use_case = UpdateWatchStatusUseCase(self.repository)

    def test_add_anime_use_case(self):
        anime = self.add_use_case.execute(title="Death Note", total_episodes=37)
        self.assertIsNotNone(anime.id)
        self.assertEqual(anime.title, "Death Note")
        
        # Verify it was saved in repo
        saved_anime = self.repository.get_by_id(anime.id)
        self.assertIsNotNone(saved_anime)
        self.assertEqual(saved_anime.title, "Death Note") # type: ignore

    def test_delete_anime_use_case(self):
        anime = self.add_use_case.execute(title="Death Note", total_episodes=37)
        anime_id = anime.id
        
        # Delete it
        self.delete_use_case.execute(anime_id)
        self.assertIsNone(self.repository.get_by_id(anime_id))
        
        # Deleting non-existent should raise ValueError
        with self.assertRaises(ValueError):
            self.delete_use_case.execute("non-existent-id")

    def test_list_animes_use_case(self):
        anime1 = self.add_use_case.execute(title="Death Note", total_episodes=37, watched_episodes=37) # Completed
        anime2 = self.add_use_case.execute(title="Hunter x Hunter", total_episodes=148, watched_episodes=20) # Watching
        anime3 = self.add_use_case.execute(title="Demon Slayer", total_episodes=26, watched_episodes=0) # Plan to Watch
        
        # 1. List all
        all_animes = self.list_use_case.execute()
        self.assertEqual(len(all_animes), 3)
        
        # 2. Filter by Completed
        completed = self.list_use_case.execute(status="Completed")
        self.assertEqual(len(completed), 1)
        self.assertEqual(completed[0].id, anime1.id)
        
        # 3. Filter by Watching
        watching = self.list_use_case.execute(status="Watching")
        self.assertEqual(len(watching), 1)
        self.assertEqual(watching[0].id, anime2.id)

    def test_rate_anime_use_case(self):
        anime = self.add_use_case.execute(title="Hunter x Hunter", total_episodes=148, watched_episodes=20)
        self.rate_use_case.execute(anime.id, 9.8)
        
        updated_anime = self.repository.get_by_id(anime.id)
        self.assertIsNotNone(updated_anime)
        self.assertEqual(updated_anime.rating, 9.8) # type: ignore

    def test_update_watch_status_use_case(self):
        anime = self.add_use_case.execute(title="Hunter x Hunter", total_episodes=148, watched_episodes=20)
        updated = self.update_watch_use_case.execute(anime.id, 148)
        
        self.assertEqual(updated.watched_episodes, 148)
        self.assertEqual(updated.status, "Completed")
        
        # In repo
        saved = self.repository.get_by_id(anime.id)
        self.assertIsNotNone(saved)
        self.assertEqual(saved.watched_episodes, 148) # type: ignore
        self.assertEqual(saved.status, "Completed") # type: ignore

    def test_update_watch_status_use_case_increment(self):
        anime = self.add_use_case.execute(title="Hunter x Hunter", total_episodes=148, watched_episodes=20)
        updated = self.update_watch_use_case.execute(anime.id, 1, is_increment=True)
        self.assertEqual(updated.watched_episodes, 21)

if __name__ == "__main__":
    unittest.main()
