from sqlalchemy import Column, Integer, String, Float
import uuid
from sqlalchemy.dialects.postgresql import UUID
from database.base import Base



class Product(Base):
    __tablename__ = "products"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer)