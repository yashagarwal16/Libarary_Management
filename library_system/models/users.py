from datetime import datetime
from utils.logger import get_logger

logger = get_logger(__name__)


class User:
    def __init__(self, username: str, password_hash: str, active: bool = True):
        if not isinstance(username, str) or not username.strip():
            raise TypeError("Username must be a non-empty string")

        if not isinstance(password_hash, str) or not password_hash.strip():
            raise TypeError("Password hash must be a valid string")

        if not isinstance(active, bool):
            raise TypeError("Active must be a boolean value")

        self.username = username
        self.__password_hash = password_hash
        self._is_active = active
        self._created_at = datetime.utcnow()

    # ✅ THIS FIXES YOUR ERROR
    @property
    def is_active(self):
        return self._is_active

    # 🔒 Internal use only (AuthManager)
    def _get_password_hash(self):
        return self.__password_hash

    def __str__(self):
        return f"username={self.username}, active={self._is_active}"

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"username='{self.username}', "
            f"active={self._is_active}, "
            f"created_at='{self._created_at.isoformat()}')"
        )

    def __eq__(self, other):
        if not isinstance(other, User):
            return NotImplemented
        return self.username == other.username


class Admin(User):
    def __init__(self, username: str, password_hash: str, active: bool = True):
        super().__init__(username, password_hash, active)
        self._role = "admin"


class Member(User):
    def __init__(self, username: str, password_hash: str, active: bool = True):
        super().__init__(username, password_hash, active)
        self._role = "member"
