import time
import hmac
from pathlib import Path

from hashing import hash_password


def dictionary_attack(target_hash, wordlist_path):

    """
    Perform a controlled offline dictionary attack
    against a hash generated in our local lab.
    """

    attempts = 0
    start_time = time.perf_counter()

    wordlist = Path(wordlist_path)

    print("\n===== DICTIONARY ATTACK STARTED =====\n")

    if not wordlist.is_file():
        print("[!] Error: Wordlist file not found.")
        return None

    try:
        with wordlist.open("r", encoding="utf-8") as file:

            for line in file:

                candidate = line.strip()

                if not candidate:
                    continue

                attempts += 1

                candidate_hash = hash_password(candidate)

                if hmac.compare_digest(candidate_hash, target_hash):

                    elapsed_time = time.perf_counter() - start_time

                    print("\n[+] MATCH FOUND!")
                    print("[+] Lab password:", candidate)

                    print("[+] Attempts:", attempts)

                    print(
                        "[+] Time taken:",
                        round(elapsed_time, 6),
                        "seconds"
                    )

                    speed = attempts / elapsed_time if elapsed_time > 0 else 0

                    return {
                        "success": True,
                        "attempts": attempts,
                        "elapsed_time": elapsed_time,
                        "speed": speed,
                        "wordlist": str(wordlist)
                    }

                print(f"[-] Attempt {attempts}: No match")

        elapsed_time = time.perf_counter() - start_time

        speed = attempts / elapsed_time if elapsed_time > 0 else 0

        print("\n[-] PASSWORD NOT FOUND")

        return {
            "success": False,
            "attempts": attempts,
            "elapsed_time": elapsed_time,
            "speed": speed,
            "wordlist": str(wordlist)
        }

    except (OSError, UnicodeError) as error:

        print("[!] Unable to read wordlist:", error)
        return None
