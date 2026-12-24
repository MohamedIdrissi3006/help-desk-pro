from sqlalchemy import Boolean, Column, Integer, String

from app.core.database import Base


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    is_global = Column(Boolean, nullable=False, default=False)