from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import yaml

with open("config.yaml") as f:
    config = yaml.safe_load(f)

db = config["database"]

DATABASE_URL = (
    f"mysql+pymysql://{db['user']}:{db['password']}@"
    f"{db['host']}:{db['port']}/{db['database']}"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
