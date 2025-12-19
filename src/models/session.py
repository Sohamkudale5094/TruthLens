from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine
from src.utils.config import DB_HOST,DB_NAME,DB_PASS,DB_PORT,DB_USER


engine = create_engine(
    f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()
db = SessionLocal()


def get_db():
    try:
        yield db
    finally:
        db.close()
