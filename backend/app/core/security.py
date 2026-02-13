from datetime import datetime, timedelta
from typing import Optional
import jwt
import hashlib
import secrets
from app.core.config import settings


def hash_password(password: str) -> str:
    """Hash a plain text password with salt."""
    # Generate a random salt
    salt = secrets.token_hex(16)
    # Hash the password with the salt
    pwdhash = hashlib.pbkdf2_hmac('sha256', 
                                  password.encode('utf-8'), 
                                  salt.encode('ascii'), 
                                  100000)
    pwdhash = pwdhash.hex()
    # Return salt and hash combined
    return salt + pwdhash


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain text password against its hash."""
    # Extract salt from stored hash
    salt = hashed_password[:32]  # First 32 chars are salt
    stored_hash = hashed_password[32:]
    # Hash the provided password with the extracted salt
    pwdhash = hashlib.pbkdf2_hmac('sha256',
                                  plain_password.encode('utf-8'),
                                  salt.encode('ascii'),
                                  100000)
    pwdhash = pwdhash.hex()
    # Compare the hashes
    return pwdhash == stored_hash


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create a JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


def verify_token(token: str, credentials_exception):
    """Verify a JWT token and return the payload."""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = {"username": username}
        return token_data
    except jwt.PyJWTError:
        raise credentials_exception