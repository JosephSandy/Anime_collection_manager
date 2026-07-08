from flask import Flask, request, jsonify
from src.interface_adapters.repositories.in_memory_anime_repository import InMemoryAnimeRepository
from src.interface_adapters.controllers.anime_controller import AnimeController

def create_app():
    app = Flask(__name__)
    
    # Initialize repository (in-memory for now) and inject it into controller
    repository = InMemoryAnimeRepository()
    controller = AnimeController(repository)

    @app.route("/animes", methods=["POST"])
    def add_anime():
        data = request.get_json()
        try:
            result = controller.add_anime(data)
            return jsonify(result.__dict__), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @app.route("/animes", methods=["GET"])
    def list_animes():
        status = request.args.get("status")
        animes = controller.list_animes(status=status)
        return jsonify([anime.__dict__ for anime in animes]), 200

    @app.route("/animes/<anime_id>/watch", methods=["POST"])
    def update_watch(anime_id):
        data = request.get_json()
        count = data.get("episodes_watched", 1)
        try:
            result = controller.update_watch_status(anime_id, count)
            return jsonify(result.__dict__), 200
        except ValueError as e:
            return jsonify({"error": str(e)}), 404

    @app.route("/animes/<anime_id>/rate", methods=["POST"])
    def rate_anime(anime_id):
        data = request.get_json()
        rating = data.get("rating")
        try:
            controller.rate_anime(anime_id, rating)
            return jsonify({"message": "Rating updated successfully"}), 200
        except ValueError as e:
            return jsonify({"error": str(e)}), 400

    @app.route("/animes/<anime_id>", methods=["DELETE"])
    def delete_anime(anime_id):
        try:
            controller.delete_anime(anime_id)
            return jsonify({"message": "Anime deleted"}), 200
        except ValueError as e:
            return jsonify({"error": str(e)}), 404

    return app