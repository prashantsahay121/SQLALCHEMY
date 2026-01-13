from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

DB_URL="postgresql://postgres:Prashant123@localhost/music_db1"

engine=create_engine(DB_URL,echo=True)

Base=declarative_base()

SessionLocal=sessionmaker(bind=engine)

print("DB Connected.")
