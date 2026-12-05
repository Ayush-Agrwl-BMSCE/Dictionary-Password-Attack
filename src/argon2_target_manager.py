import json
import os
from pathlib import Path
from datetime import datetime
from getpass import getpass

from argon2_hashing import hash_password_argon2


TARGET_DIR = Path("targets")
TARGET_FILE = TARGET_DIR / "argon2_lab_target.json"


def create_argon2_target():

    print("\n===== ARGON2ID LAB TARGET CREATION =====")

    password = getpass("Enter a password for your Argon2 lab target: ")

    if not password:
        print("[!] Password cannot be empty.")
        return False

    target_hash = hash_password_argon2(password)

    target_data = {
        "algorithm": "Argon2id",
        "password_hash": target_hash,
        "created_at": datetime.now().isoformat(timespec="seconds")
    }

    try:
        TARGET_DIR.mkdir(parents=True, exist_ok=True)

        with TARGET_FILE.open("w", encoding="utf-8") as file:
            json.dump(target_data, file, indent=4)

        os.chmod(TARGET_FILE, 0o600)

        print("\n[+] Argon2id lab target created successfully.")
        print("[+] Original password was not stored.")
        print("[+] Target file:", TARGET_FILE)

        return True

    except OSError as error:
        print("[!] Unable to create target:", error)
        return False


def load_argon2_target():

    if not TARGET_FILE.is_file():
        print("[!] No Argon2id target found. Create one first.")
        return None

    try:
        with TARGET_FILE.open("r", encoding="utf-8") as file:
            target_data = json.load(file)

        if target_data.get("algorithm") != "Argon2id":
            print("[!] Unsupported hash algorithm.")
            return None

        target_hash = target_data.get("password_hash")

        if not isinstance(target_hash, str) or not target_hash.startswith("$argon2id$"):
            print("[!] Invalid Argon2id hash.")
            return None

        return target_data

    except (OSError, json.JSONDecodeError) as error:
        print("[!] Unable to load target:", error)
        return None
