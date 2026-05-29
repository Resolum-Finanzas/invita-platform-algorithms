from sqlalchemy import Column, String
from sqlalchemy.orm import Mapped
from datetime import datetime

from sqlalchemy.testing.schema import mapped_column

from app.shared.infrastructure.persistence.mysql.model.declarative_base import ORMBase


class BaseModelORM(ORMBase):
    """
    Base Model Class for SQLAlchemy that defines common columns

    Attributes:
        id (str): Unique identifier for the record, primary key
        created_at (datetime): Timestamp when the record was created
        updated_at (datetime): Timestamp when the record was last updated
    """
    __abstract__ = True

    id: Mapped[str] = Column(String(36), primary_key=True, index=True)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now())
    updated_at: Mapped[datetime] = mapped_column(default=datetime.now())