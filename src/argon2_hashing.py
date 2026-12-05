from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError


password_hasher = PasswordHasher()


def hash_password_argon2(password):
    """Generate a salted Argon2id password hash."""
    return password_hasher.hash(password)


def verify_password_argon2(encoded_hash, candidate):
    """Check whether a candidate password matches the stored hash."""
    try:
        return password_hasher.verify(encoded_hash, candidate)
    except VerifyMismatchError:
        return False
