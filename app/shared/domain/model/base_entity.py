from dataclasses import dataclass, field
from datetime import datetime

import uuid

@dataclass(kw_only=True)
class BaseEntity:
    """
    Base entity class to be inherited by all entities

    Attributes:
        id (str): Unique identifier for the entity
        created_at (datetime): Date and time when the entity was created
        updated_at (datetime): Date and time when the entity was last updated
    """

    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)