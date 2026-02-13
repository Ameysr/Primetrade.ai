from app.database import engine, Base
from app.models.user import User
from app.core.security import hash_password
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine, text
from app.core.config import settings

def create_tables():
    """Create all database tables."""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully!")

def create_admin_user():
    """Create an admin user if one doesn't exist."""
    # Create a new session
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()

    try:
        # Check if admin user already exists
        result = db.execute(text("SELECT id FROM users WHERE username = :username OR email = :email"),
                           {"username": settings.ADMIN_USERNAME,
                            "email": settings.ADMIN_EMAIL})

        if result.fetchone():
            print("Admin user already exists")
            return

        # Create admin user
        admin_username = settings.ADMIN_USERNAME
        admin_email = settings.ADMIN_EMAIL
        admin_password = settings.ADMIN_PASSWORD
        hashed_password = hash_password(admin_password)

        db.execute(text("""
            INSERT INTO users (username, email, hashed_password, role, is_active)
            VALUES (:username, :email, :hashed_password, 'admin', true)
        """), {
            "username": admin_username,
            "email": admin_email,
            "hashed_password": hashed_password
        })

        db.commit()
        print(f"Admin user '{admin_username}' created successfully!")

    except Exception as e:
        print(f"Error creating admin user: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_tables()
    create_admin_user()