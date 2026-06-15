from sqlalchemy import Boolean, Column, Integer, String

from src.database import Base


class Todos(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(String(100), nullable=False)
    complete = Column(Boolean, default=False, nullable=False)
