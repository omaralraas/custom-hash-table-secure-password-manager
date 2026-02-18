import os
import hashlib

# Optional encryption support
try:
    from cryptography.fernet import Fernet
except ImportError:
    Fernet = None


# =========================
# SALT GENERATION
# =========================

def generate_salt():
    """
    Generate a cryptographically secure 16-byte salt.
    """
    return os.urandom(16)


# =========================
# PASSWORD HASHING
# =========================

def hash_password(password: str, salt: bytes) -> str:
    """
    Hash a password using SHA-256 with salt.
    Returns hexadecimal string.
    """
    return hashlib.sha256(salt + password.encode()).hexdigest()


def verify_password(stored_hash: str, password_attempt: str, salt: bytes) -> bool:
    """
    Verify if the provided password matches the stored hash.
    """
    attempt_hash = hashlib.sha256(salt + password_attempt.encode()).hexdigest()
    return attempt_hash == stored_hash


# =========================
# OPTIONAL SYMMETRIC ENCRYPTION
# =========================

def generate_key():
    """
    Generate a Fernet encryption key.
    """
    if Fernet is None:
        raise ImportError("cryptography package is not installed.")
    return Fernet.generate_key()


def encrypt_data(data: str, key: bytes) -> bytes:
    """
    Encrypt string data using Fernet.
    """
    if Fernet is None:
        raise ImportError("cryptography package is not installed.")

    f = Fernet(key)
    return f.encrypt(data.encode())


def decrypt_data(token: bytes, key: bytes) -> str:
    """
    Decrypt Fernet encrypted data.
    """
    if Fernet is None:
        raise ImportError("cryptography package is not installed.")

    f = Fernet(key)
    return f.decrypt(token).decode()
