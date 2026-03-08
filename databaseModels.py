# Import base class generator
from sqlalchemy.ext.declarative import declarative_base

# Import SQL column types
from sqlalchemy import Column, Integer, Float, String

# Base class used by SQLAlchemy models
Base = declarative_base()


# Product table model
class Product(Base):

    # Table name in PostgreSQL
    __tablename__ = "products"

    # Table columns
    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    description = Column(String)

    price = Column(Float)

    quantity = Column(Integer)

class Book(Base):

    # table name
    __tablename__ = "books"

    id = Column(Integer, primary_key = True, index = True)
    title = Column(String)
    author = Column(String)
    price = Column(Float)
    quantity = Column(Integer)
