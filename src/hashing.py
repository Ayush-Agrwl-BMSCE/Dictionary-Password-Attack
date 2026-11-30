import hashlib

def hash_password(password):
    """
    Generate a SHA-256 hash of a password.
    """

    password_bytes = password.encode("utf-8")

    hash_object = hashlib.sha256(password_bytes)

    return hash_object.hexdigest()


if __name__ == "__main__":

    test_password = "hello123"

    hashed_password = hash_password(test_password)

    print("\n===== PASSWORD HASHING MODULE =====")

    print("Original Password:", test_password)

    print("Generated SHA-256 Hash:", hashed_password)

    print("\nHash generation completed.")
