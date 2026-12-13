from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base

DATABASE_URL = "sqlite:///durable_agent.db"

engine = create_engine(
    DATABASE_URL,
    echo= True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False,
)


Base.metadata.create_all(bind= engine)