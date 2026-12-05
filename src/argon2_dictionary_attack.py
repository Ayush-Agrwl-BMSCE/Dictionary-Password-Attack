import time
from pathlib import Path

from argon2_hashing import verify_password_argon2


def run_argon2_dictionary_attack(target_hash, wordlist_path):

    print("\n===== ARGON2ID DICTIONARY ATTACK =====")

    wordlist = Path(wordlist_path)

    if not wordlist.is_file():
        print("[!] Wordlist file not found.")
        return None

    attempts = 0
    found = False
    start_time = time.perf_counter()

    try:
        with wordlist.open("r", encoding="utf-8") as file:

            for line in file:

                candidate = line.strip()

                if not candidate:
                    continue

                attempts += 1

                print(f"[*] Attempt {attempts}: Testing candidate...")

                if verify_password_argon2(target_hash, candidate):

                    elapsed_time = time.perf_counter() - start_time

                    print("\n[+] PASSWORD FOUND!")
                    print("[+] Recovered password:", candidate)

                    found = True
                    break

        elapsed_time = time.perf_counter() - start_time

        speed = attempts / elapsed_time if elapsed_time > 0 else 0

        if not found:
            print("\n[-] Password not found in the wordlist.")

        return {
            "success": found,
            "attempts": attempts,
            "elapsed_time": elapsed_time,
            "speed": speed,
            "wordlist": str(wordlist)
        }

    except OSError as error:
        print("[!] Unable to read wordlist:", error)
        return None
