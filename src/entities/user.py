import re
import uuid
from typing import Optional

class User:
    """
    Business Entity: User
    Represents a user of the Anime Collection Manager.

    Business Rules:
    1. Username cannot be empty.
    2. Username must be at least 3 characters long.
    3. Email, if provided, must be in a valid format.
    """
    _EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

    def __init__(self, username: str, email: Optional[str] = None, id: Optional[str] = None, password: Optional[str]= None):
        self.id = id if id else str(uuid.uuid4())
        self.username = username
        self.email = email
        self.password = password
        self._validate()

    def _validate(self) -> None:
        # Rule 1: Username must not be empty
        if not self.username or not isinstance(self.username, str) or not self.username.strip():
            raise ValueError("Business Rule Violation: Username cannot be empty.")
        # Rule 2: Username must be at least 3 characters
        if len(self.username.strip()) < 3:
            raise ValueError("Business Rule Violation: Username must be at least 3 characters long.")
        # Rule 3: Email format validation (if provided)
        if self.email is not None and not self._EMAIL_REGEX.match(self.email):
            raise ValueError("Business Rule Violation: Email format is invalid.")
        # Rule 4: Password must not be empty
        if self.password is not None and (not isinstance(self.password, str) or not self.password.strip()):
            raise ValueError("Business Rule Violation: Password cannot be empty.")

    def rename(self, new_username: str) -> None:
        """
        Business Rule: Renames the user, re-validating the new username.
        Rolls back to the previous username if validation fails.
        """
        previous_username = self.username
        self.username = new_username
        try:
            self._validate()
        except ValueError:
            self.username = previous_username
            raise