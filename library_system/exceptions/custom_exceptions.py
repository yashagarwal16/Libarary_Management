class ValidationError(Exception):
    pass

class AuthenticationError(Exception):
    pass
class AuthorizationError(Exception):
    pass
class DuplicateUserError(Exception):
    pass

class UserNotFoundError(Exception):
    pass

class InactiveUserError(Exception):
    pass
class TypeError(Exception):
    pass
class BookNotFoundError(Exception):
    pass