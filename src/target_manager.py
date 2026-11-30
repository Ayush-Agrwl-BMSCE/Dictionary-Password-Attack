import json
import os
from pathlib import Path
from datetime import datetime
from getpass import getpass

from hashing import hash_password


TARGET_DIR = Path("targets")
TARGET_FILE = TARGET_DIR / "lab_target.json"


def create_target():

    print("\n===== LAB TARGET CREATION =====")

    password = getpass("Enter a password for your lab target: ")

    if not password:
        print("[!] Password cannot be empty.")
        return False

    target_hash = hash_password(password)

    target_data = {
        "algorithm": "SHA-256",
        "password_hash": target_hash,
        "created_at": datetime.now().isoformat(timespec="seconds")
    }

    try:
        TARGET_DIR.mkdir(parents=True, exist_ok=True)

        with TARGET_FILE.open("w", encoding="utf-8") as file:
            json.dump(target_data, file, indent=4)

        os.chmod(TARGET_FILE, 0o600)

        print("\n[+] Lab target created successfully.")
        print("[+] Hash algorithm: SHA-256")
        print("[+] Target file:", TARGET_FILE)
        print("[+] Original password was not stored.")

        return True

    except OSError as error:
        print("[!] Unable to create target:", error)
        return False


def load_target():

    if not TARGET_FILE.is_file():
        print("[!] No lab target found. Create one first.")
        return None

    try:
        with TARGET_FILE.open("r", encoding="utf-8") as file:
            target_data = json.load(file)

        if target_data.get("algorithm") != "SHA-256":
            print("[!] Unsupported hash algorithm.")
            return None

        target_hash = target_data.get("password_hash")

        if not isinstance(target_hash, str) or len(target_hash) != 64:
            print("[!] Invalid target hash.")
            return None

        return target_data

    except (OSError, json.JSONDecodeError) as error:
        print("[!] Unable to load target:", error)
        return None
