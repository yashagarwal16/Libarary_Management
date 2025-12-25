from exceptions.custom_exceptions import AuthorizationError,InactiveUserError
from utils.logger import get_logger

logger = get_logger(__name__)


ADD_BOOK="ADD Books"
REMOVE_BOOK="Remove book"
VIEW_ALL_USERS="view books"
BORROW_BOOK="borrow books"
RETURN_BOOK="return book"

Role_Permission={
    "admin":{
        ADD_BOOK,
        REMOVE_BOOK,
        VIEW_ALL_USERS
    },
    "member": {
        BORROW_BOOK,
        RETURN_BOOK
    }
}

def check_permission(user, action: str):
    if not user.is_active:
        raise InactiveUserError("Inactive users are not allowed to perform actions")

    role = getattr(user, "_role", None)
    if role not in ROLE_PERMISSIONS:
        raise AuthorizationError("User role is not authorized")

 
    allowed_actions = ROLE_PERMISSIONS[role]

    if action not in allowed_actions:
        raise AuthorizationError(
            f"Action '{action}' is not allowed for role '{role}'"
        )

    return True