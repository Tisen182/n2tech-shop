<<<<<<< HEAD
from sqlalchemy.orm import Session
from database import SessionLocal
from models import User
from routers.auth import hash_password

def seed_users():
    db = SessionLocal()
    
    # Define users to seed (Admin first, then others)
    users_to_seed = [
        {
            "first_name": "Admin", 
            "last_name": "User", 
            "email": "admin@n2tech.com", 
            "password": "admin123", 
            "role": "admin"
        },
        {"first_name": "Alice", "last_name": "Smith", "email": "alice@example.com", "password": "password123", "role": "customer"},
        {"first_name": "Bob", "last_name": "Johnson", "email": "bob@example.com", "password": "password123", "role": "customer"},
        {"first_name": "Charlie", "last_name": "Brown", "email": "charlie@example.com", "password": "password123", "role": "customer"}
    ]
    
    for u in users_to_seed:
        existing = db.query(User).filter(User.email == u["email"]).first()
        if existing:
            print(f"User {u['email']} already exists. Skipping.")
            continue
            
        new_user = User(
            first_name=u["first_name"],
            last_name=u["last_name"],
            email=u["email"],
            password_hash=hash_password(u["password"]),
            role=u["role"]
        )
        db.add(new_user)
        print(f"Created user: {u['email']} ({u['role']})")
        
    db.commit()
    db.close()
    print("User seeding complete.")

if __name__ == "__main__":
    seed_users()
=======
from sqlalchemy.orm import Session
from database import SessionLocal
from models import User
from routers.auth import hash_password

def seed_users():
    db = SessionLocal()
    
    # Define users to seed (Admin first, then others)
    users_to_seed = [
        {
            "first_name": "Admin", 
            "last_name": "User", 
            "email": "admin@n2tech.com", 
            "password": "admin123", 
            "role": "admin"
        },
        {"first_name": "Alice", "last_name": "Smith", "email": "alice@example.com", "password": "password123", "role": "customer"},
        {"first_name": "Bob", "last_name": "Johnson", "email": "bob@example.com", "password": "password123", "role": "customer"},
        {"first_name": "Charlie", "last_name": "Brown", "email": "charlie@example.com", "password": "password123", "role": "customer"}
    ]
    
    for u in users_to_seed:
        existing = db.query(User).filter(User.email == u["email"]).first()
        if existing:
            print(f"User {u['email']} already exists. Skipping.")
            continue
            
        new_user = User(
            first_name=u["first_name"],
            last_name=u["last_name"],
            email=u["email"],
            password_hash=hash_password(u["password"]),
            role=u["role"]
        )
        db.add(new_user)
        print(f"Created user: {u['email']} ({u['role']})")
        
    db.commit()
    db.close()
    print("User seeding complete.")

if __name__ == "__main__":
    seed_users()
>>>>>>> cad25c1464ccaae415f8921a4a451638d87fa508
