from db import SessionLocal
from models import Users
from sqlalchemy.orm import joinedload


session = SessionLocal()

users = session.query(Users).all()

for u in users:
    print(u.id, u.name, u.email, u.created_at)

session.close()
