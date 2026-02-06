from sqlalchemy import create_engine

# PostgreSQL connection string
engine = create_engine(
    "postgresql://postgres:root@localhost:5432/insurance_db"
)
