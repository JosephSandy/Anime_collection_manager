import uuid
from typing import Optional

class Anime:

    def __init__(self, title: str, total_episodes: Optional[int] = None, watched_episodes: int = 0, 
                 rating: Optional[float] = None, status: Optional[str] = None, id: Optional[str] = None):
        self.id = id if id else str(uuid.uuid4())
        self.title = title
        self.total_episodes = total_episodes
        self.watched_episodes = watched_episodes
        self.rating = rating
        
        # Enforce business rules validation
        self._validate()
        
        # Determine status automatically based on progress if status is not explicitly set
        if status is None:
            self._update_status_from_progress()
        else:
            self.status = status
            self._validate_status()

    def _validate(self) -> None:
        # Rule 1: Title must not be empty
        if not self.title or not isinstance(self.title, str) or not self.title.strip():
            raise ValueError("Business Rule Violation: Anime title cannot be empty.")
        
        # Rule 2: Total episodes must be >= 1 (if set)
        if self.total_episodes is not None:
            if not isinstance(self.total_episodes, int) or self.total_episodes < 1:
                raise ValueError("Business Rule Violation: Total episodes must be at least 1.")
            
        # Rule 3: Watched episodes must be between 0 and total episodes
        if not isinstance(self.watched_episodes, int) or self.watched_episodes < 0:
            raise ValueError("Business Rule Violation: Watched episodes cannot be negative.")
        if self.total_episodes is not None and self.watched_episodes > self.total_episodes:
            raise ValueError(f"Business Rule Violation: Watched episodes must be between 0 and {self.total_episodes}.")
            
        # Rule 4: Rating validation
        if self.rating is not None:
            if not isinstance(self.rating, (int, float)):
                raise ValueError("Business Rule Violation: Rating must be a number.")
            if self.rating < 1.0 or self.rating > 10.0:
                raise ValueError("Business Rule Violation: Rating must be between 1.0 and 10.0.")

    def _validate_status(self) -> None:
        valid_statuses = ["Plan to Watch", "Watching", "Completed", "Dropped"]
        if self.status not in valid_statuses:
            raise ValueError(f"Business Rule Violation: Status must be one of {valid_statuses}.")

    def _update_status_from_progress(self) -> None:
        if self.watched_episodes == 0:
            self.status = "Plan to Watch"
        elif self.total_episodes is not None and self.watched_episodes == self.total_episodes:
            self.status = "Completed"
        else:
            self.status = "Watching"

    def update_progress(self, count: int) -> None:
    
        if not isinstance(count, int) or count < 0:
            raise ValueError("Business Rule Violation: Watched episodes cannot be negative.")
        if self.total_episodes is not None and count > self.total_episodes:
            raise ValueError(f"Business Rule Violation: Watched episodes must be between 0 and {self.total_episodes}.")
        self.watched_episodes = count
        self._update_status_from_progress()

    def set_rating(self, value: Optional[float]) -> None:
       
        if value is not None:
            if not isinstance(value, (int, float)):
                raise ValueError("Business Rule Violation: Rating must be a number.")
            if value < 1.0 or value > 10.0:
                raise ValueError("Business Rule Violation: Rating must be between 1.0 and 10.0.")
            if self.status == "Plan to Watch" and self.watched_episodes == 0:
                raise ValueError("Business Rule Violation: Cannot rate an anime that you haven't started watching.")
        self.rating = value

    def set_status(self, value: str) -> None:
       
        self.status = value
        self._validate_status()
