import unittest
import json
from src.frameworks.web.flask_app import create_app

class TestFlaskAPI(unittest.TestCase):
    """
    Integration tests for the Flask Web API endpoints.
    """
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()
        self.app.testing = True

    def test_add_anime_endpoint(self):
        payload = {
            "title": "Jujutsu Kaisen",
            "total_episodes": 24,
            "watched_episodes": 12,
            "status": "Watching"
        }
        response = self.client.post(
            "/animes",
            data=json.dumps(payload),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data["title"], "Jujutsu Kaisen")
        self.assertEqual(data["total_episodes"], 24)
        self.assertEqual(data["watched_episodes"], 12)
        self.assertEqual(data["status"], "Watching")
        self.assertIn("id", data)

    def test_add_anime_invalid(self):
        # Empty title
        payload = {"title": "", "total_episodes": 12}
        response = self.client.post(
            "/animes",
            data=json.dumps(payload),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 400)

    def test_list_animes_endpoint(self):
        # Post one first
        payload = {"title": "Chainsaw Man", "total_episodes": 12}
        self.client.post("/animes", data=json.dumps(payload), content_type="application/json")
        
        response = self.client.get("/animes")
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(len(data) >= 1)
        self.assertEqual(data[0]["title"], "Chainsaw Man")

    def test_update_watch_endpoint(self):
        # Post one
        payload = {"title": "Chainsaw Man", "total_episodes": 12}
        res_post = self.client.post("/animes", data=json.dumps(payload), content_type="application/json")
        anime_id = json.loads(res_post.data)["id"]
        
        # Update watch
        update_payload = {"episodes_watched": 6}
        response = self.client.post(
            f"/animes/{anime_id}/watch",
            data=json.dumps(update_payload),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data["watched_episodes"], 6)
        self.assertEqual(data["status"], "Watching")

    def test_rate_endpoint(self):
        # Post one and watch some
        payload = {"title": "Mob Psycho 100", "total_episodes": 12, "watched_episodes": 5}
        res_post = self.client.post("/animes", data=json.dumps(payload), content_type="application/json")
        anime_id = json.loads(res_post.data)["id"]
        
        # Rate
        rate_payload = {"rating": 9.5}
        response = self.client.post(
            f"/animes/{anime_id}/rate",
            data=json.dumps(rate_payload),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 200)
        
        # Verify rating in list
        res_list = self.client.get("/animes")
        data_list = json.loads(res_list.data)
        anime = [a for a in data_list if a["id"] == anime_id][0]
        self.assertEqual(anime["rating"], 9.5)

    def test_delete_endpoint(self):
        # Post one
        payload = {"title": "Mob Psycho 100", "total_episodes": 12}
        res_post = self.client.post("/animes", data=json.dumps(payload), content_type="application/json")
        anime_id = json.loads(res_post.data)["id"]
        
        # Delete
        response = self.client.delete(f"/animes/{anime_id}")
        self.assertEqual(response.status_code, 200)
        
        # Verify deleted
        res_list = self.client.get("/animes")
        data_list = json.loads(res_list.data)
        self.assertFalse(any(a["id"] == anime_id for a in data_list))

if __name__ == "__main__":
    unittest.main()
