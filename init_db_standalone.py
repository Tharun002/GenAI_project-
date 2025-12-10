from src.common.db import Base, engine
from src.common import models  # important: this registers the tables

def init_db():
    print(">>> INIT SCRIPT RAN")
    print(">>> ENGINE:", engine)

    print(">>> Creating tables now...")
    Base.metadata.create_all(bind=engine)
    print(">>> Tables created successfully!")

if __name__ == "__main__":
    init_db()
