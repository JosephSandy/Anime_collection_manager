import uuid
from typing import List, Optional


class Collection:
    def __init__(self, user_id: str, name: str, anime_ids: Optional[List[str]] = None,
                 id: Optional[str] = None):
        self.id = id if id else str(uuid.uuid4())
        self.user_id = user_id
        self.name = name
        # Use a copy so external code can't mutate our internal list by reference
        self.anime_ids: List[str] = list(anime_ids) if anime_ids else []

        self._validate()

    def _validate(self) -> None:
        # Rule 1: Name must not be empty
        if not self.name or not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Business Rule Violation: Collection name cannot be empty.")

        # Rule 2: Must belong to a user
        if not self.user_id or not isinstance(self.user_id, str) or not self.user_id.strip():
            raise ValueError("Business Rule Violation: Collection must belong to a user (user_id is required).")

        # Rule 3: No duplicate anime IDs
        if len(self.anime_ids) != len(set(self.anime_ids)):
            raise ValueError("Business Rule Violation: Collection cannot contain duplicate anime entries.")

    def add_anime(self, anime_id: str) -> None:
    
        if anime_id in self.anime_ids:
            raise ValueError(f"Business Rule Violation: Anime '{anime_id}' is already in this collection.")
        self.anime_ids.append(anime_id)

    def remove_anime(self, anime_id: str) -> None:
        if anime_id not in self.anime_ids:
            raise ValueError(f"Business Rule Violation: Anime '{anime_id}' is not in this collection.")
        self.anime_ids.remove(anime_id)

    def rename(self, new_name: str) -> None:
        previous_name = self.name
        self.name = new_name
        try:
            self._validate()
        except ValueError:
            self.name = previous_name
            raise
