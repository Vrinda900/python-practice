import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base,Session
from pathlib import Path

load_dotenv()
BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DB_URL = f"sqlite:///{(BASE_DIR / 'patient.db').as_posix()}"
DB_URL = os.getenv("DATABASE_URL", DEFAULT_DB_URL)
connect_args={"check_same_thread": False} if DB_URL.startswith("sqlite") else {}
engine=create_engine(DB_URL, connect_args=connect_args)
sessionLocal=sessionmaker(bind=engine)
print("Using database:", os.path.abspath(engine.url.database))
Base=declarative_base()

def get_db():
    db=sessionLocal()
    try:
        yield db
    finally:
        db.close()