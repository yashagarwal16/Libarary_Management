from argon2 import PasswordHasher

from models.users import (Admin,Member)
from exceptions.custom_exceptions import (
    ValidationError,
    DuplicateUserError,
    UserNotFoundError,
    AuthenticationError,
    InactiveUserError
)

from utils.logger import get_logger
logger = get_logger(__name__)



class AuthManager:
    """
    Handles user registration and authentication.
    Responsible ONLY for authentication logic.
    """

    def __init__(self):
        self._hasher = PasswordHasher()

        self._users = {}

    def register_user(self, username: str, password: str, role: str):
        """
        Register a new user (Admin or Member).
        Returns the created user object.
        """

        if not isinstance(username, str) or not username.strip():
            raise ValidationError("Username must be a non-empty string")
            

        if not isinstance(password, str) or not password.strip():
            raise ValidationError("Password must be a non-empty string")

        
        if username in self._users:
            logger.warning(f"Duplicate registration attempt: {username}")

            raise DuplicateUserError(f"User '{username}' already exists")
            
        


        password_hash = self._hash_password(password)

       
        if role == "admin":
            user = Admin(username, password_hash)
        elif role == "member":
            user = Member(username, password_hash)
        else:
            raise ValidationError("Invalid role. Must be 'admin' or 'member'")

       
        self._users[username] = user

        logger.info(f"User registered: {username} | role={role}")
        return user

    def login_user(self, username: str, password: str):
        """
        Authenticate a user and return the User object.
        """

        
        user = self._users.get(username)
        if not user:
            raise UserNotFoundError("User not found")

        
        if not user.is_active:
            raise InactiveUserError("User account is inactive")

        
        if not self._verify_password(password, user._get_password_hash()):
            raise AuthenticationError("Invalid password")
        logger.info(f"User logged in: {username}")

        return user


    def _hash_password(self, password: str) -> str:

        return self._hasher.hash(password)

    def _verify_password(self, password: str, password_hash: str) -> bool:
        try:
            return self._hasher.verify(password_hash, password)
        except Exception:
            return False
