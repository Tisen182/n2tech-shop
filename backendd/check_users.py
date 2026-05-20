from sqlalchemy.orm import Session
from database import SessionLocal
from models import User

def list_users():
    db = SessionLocal()
    users = db.query(User).all()
    print(f"Total users found: {len(users)}")
    for user in users:
        print(f"ID: {user.id}, Name: {user.first_name} {user.last_name}, Email: {user.email}")
    db.close()

if __name__ == "__main__":
    list_users()
