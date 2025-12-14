from sqlalchemy.engine import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DB_URL = 'postgresql://postgres:admin@localhost/airbnb'
engine = create_engine(DB_URL)


SessionLocal = sessionmaker(bind=engine)


Base = declarative_base()


def get_db():
    return None