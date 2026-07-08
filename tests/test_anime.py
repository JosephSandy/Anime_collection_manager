import unittest
from src.entities.anime import Anime

class TestAnimeEntity(unittest.TestCase):
    """
    Unit tests for the Anime domain entity and its business rules.
    """
    
    def test_create_valid_anime(self):
        # Should succeed
        anime = Anime(title="Naruto", total_episodes=220)
        self.assertEqual(anime.title, "Naruto")
        self.assertEqual(anime.total_episodes, 220)
        self.assertEqual(anime.watched_episodes, 0)
        self.assertEqual(anime.status, "Plan to Watch")
        self.assertIsNone(anime.rating)
        self.assertIsNotNone(anime.id)

    def test_invalid_title(self):
        # Empty title should raise ValueError
        with self.assertRaises(ValueError):
            Anime(title="", total_episodes=12)
        with self.assertRaises(ValueError):
            Anime(title="   ", total_episodes=12)
        with self.assertRaises(ValueError):
            Anime(title=None, total_episodes=12) # type: ignore

    def test_invalid_episodes_count(self):
        # Total episodes count must be at least 1
        with self.assertRaises(ValueError):
            Anime(title="Bleach", total_episodes=0)
        with self.assertRaises(ValueError):
            Anime(title="Bleach", total_episodes=-5)

    def test_invalid_episodes_watched(self):
        # Watched count cannot exceed total count or be negative
        with self.assertRaises(ValueError):
            Anime(title="Bleach", total_episodes=10, watched_episodes=11)
        with self.assertRaises(ValueError):
            Anime(title="Bleach", total_episodes=10, watched_episodes=-1)

    def test_status_transitions(self):
        # 1. Zero watched -> Plan to Watch
        anime = Anime(title="Frieren", total_episodes=28, watched_episodes=0)
        self.assertEqual(anime.status, "Plan to Watch")
        
        # 2. Update to intermediate -> Watching
        anime.update_progress(14)
        self.assertEqual(anime.status, "Watching")
        
        # 3. Update to completed -> Completed
        anime.update_progress(28)
        self.assertEqual(anime.status, "Completed")
        
        # 4. Starting with complete -> Completed
        anime2 = Anime(title="Cyberpunk", total_episodes=10, watched_episodes=10)
        self.assertEqual(anime2.status, "Completed")

    def test_rating_validations(self):
        # Valid rating
        anime = Anime(title="Attack on Titan", total_episodes=25, watched_episodes=5)
        anime.set_rating(9.5)
        self.assertEqual(anime.rating, 9.5)
        
        # Invalid rating range
        with self.assertRaises(ValueError):
            anime.set_rating(0.5)
        with self.assertRaises(ValueError):
            anime.set_rating(11.0)
            
        # Rating when Plan to Watch and 0 watched should raise ValueError
        anime_plan = Anime(title="Steins;Gate", total_episodes=24, watched_episodes=0)
        with self.assertRaises(ValueError):
            anime_plan.set_rating(8.0)

if __name__ == "__main__":
    unittest.main()
