# Anime Collection Manager

A simple anime collection manager implemented with Clean Architecture principles.
It supports both an interactive CLI and a Flask-based web API, with in-memory repositories for persistence during runtime.

## Features

- Add, list, update, rate, and delete anime entries
- Create user accounts
- Create anime collections for users
- Add and remove anime from collections
- CLI interface for interactive management
- Flask web API for anime operations

## Architecture

The project is structured using Clean Architecture concepts:

- `src/entities/`: Domain models (`Anime`, `User`, `Collection`)
- `src/use_cases/`: Application business rules and use case classes
- `src/interface_adapters/`: Controllers and in-memory repository adapters
- `src/frameworks/cli/`: CLI application implementation
- `src/frameworks/web/`: Flask web application implementation

## Requirements

- Python 3.10+ (recommended)
- Flask (for the web API)

Install dependencies manually, for example:

```bash
pip install Flask
```

## Running the CLI

Start the interactive CLI by running:

```bash
python main_cli.py
```

In the CLI you can:

1. Add an anime
2. List all animes
3. Update watched episodes
4. Rate an anime
5. Delete an anime
6. Create a user
7. Create a collection
8. Add anime to a collection
9. List collections for a user
10. Delete a collection
11. Remove anime from a collection
12. Exit

## Running the Web API

Start the web server by running:

```bash
python main_web.py
```

By default the Flask app runs on port `5000`.

### Available endpoints

- `POST /animes`
  - Create a new anime
  - Example body:
    ```json
    {
      "title": "My Favorite Anime",
      "total_episodes": 24
    }
    ```

- `GET /animes`
  - List all animes
  - Optional query parameter: `status`

- `POST /animes/<anime_id>/watch`
  - Update episodes watched for an anime
  - Example body:
    ```json
    { "episodes_watched": 1 }
    ```

- `POST /animes/<anime_id>/rate`
  - Rate an anime
  - Example body:
    ```json
    { "rating": 8.5 }
    ```

- `DELETE /animes/<anime_id>`
  - Delete an anime by ID

## Notes

- Data is stored in memory only, so all collections and entries are lost when the app stops.
- The web layer currently exposes anime CRUD and rating/watch status endpoints.
- The CLI includes additional functionality for users and collections.

## Testing

Run the test suite with `pytest`:

```bash
python -m pytest
```

## Project layout

- `main.py` - application entrypoint with mode selection
- `main_cli.py` - launch the CLI interface
- `main_web.py` - launch the Flask web API
- `src/` - application source code
- `tests/` - unit tests and integration tests
