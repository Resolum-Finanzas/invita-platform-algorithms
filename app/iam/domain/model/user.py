from dataclasses import dataclass

from app.shared.domain.model.base_entity import BaseEntity


@dataclass
class User(BaseEntity):
    """
    Represents a user in the system.

    This is a domain entity that encapsulates the business rules
    and invariants for user management.

    Attributes:
        email (str): The user's email address (used for authentication)
        hashed_password (str): The user's hashed password
    """
    email: str
    hashed_password: str