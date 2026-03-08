# Import SQLAlchemy tools
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

# Database connection string
# Format: postgresql://username:password@host:port/database
DATABASE_URL = "postgresql://sahilarneja:xyz@localhost:5432/fastapi_db"

# Create database engine
engine = create_engine(DATABASE_URL)

# Create session factory for database operations
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)