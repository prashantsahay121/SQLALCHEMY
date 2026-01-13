from db import SessionLocal
from models import Users

session = SessionLocal()

user1 = Users(name="Prashant Kumar", email="prashant@gmail.com", password="pass123")
user2 = Users(name="Amit Sharma", email="amit@gmail.com", password="amit@123")

session.add_all([user1, user2])
session.commit()

session.close()

print("Data inserted")
