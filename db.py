from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

url="postgresql://postgres:password@localhost:5432/bookstore"
engine=create_engine(url)
SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base=declarative_base()

def getDb():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
def createTable():
    Base.metadata.create_all(bind=engine)