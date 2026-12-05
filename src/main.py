
import os
from pathlib import Path
from datetime import datetime
from getpass import getpass

from hashing import hash_password
from dictionary_attack import dictionary_attack
from target_manager import create_target, load_target
from argon2_hashing import hash_password_argon2
from argon2_dictionary_attack import run_argon2_dictionary_attack
from argon2_target_manager import create_argon2_target, load_argon2_target


DEFAULT_WORDLIST = Path("wordlist/passwords.txt")
REPORT_DIR = Path("reports")

ALGORITHMS = {
    "SHA-256": {
        "load": load_target,
        "attack": dictionary_attack,
        "hash": hash_password,
    },
    "Argon2id": {
        "load": load_argon2_target,
        "attack": run_argon2_dictionary_attack,
        "hash": hash_password_argon2,
    },
}


def display_banner():

    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 60)
    print("          DICTIONARY PASSWORD ATTACK SIMULATOR")
    print("=" * 60)
    print("          Cybersecurity Assessment Project")
    print("          Python | SHA-256 & Argon2id")
    print("=" * 60)


def display_menu():

    print("\n[1] Create SHA-256 Lab Target")
    print("[2] Create Argon2id Lab Target")
    print("[3] Run SHA-256 Dictionary Attack")
    print("[4] Run Argon2id Dictionary Attack")
    print("[5] Generate Password Hash (SHA-256 / Argon2id)")
    print("[6] Exit")

    print("\n" + "-" * 60)


def save_report(algorithm, target_hash, result):

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_path = REPORT_DIR / f"attack_report_{timestamp}.txt"

    status = "PASSWORD FOUND" if result["success"] else "PASSWORD NOT FOUND"

    report_content = f"""
=============================================
       DICTIONARY ATTACK EXPERIMENT REPORT
=============================================

Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Hash Algorithm: {algorithm}

Target Hash: {target_hash}

Wordlist: {result["wordlist"]}

Attack Status: {status}

Total Attempts: {result["attempts"]}

Execution Time: {result["elapsed_time"]:.6f} seconds

Processing Speed: {result["speed"]:.2f} candidates/second

=============================================
             END OF REPORT
=============================================
"""

    report_path.write_text(report_content, encoding="utf-8")

    print("\n[+] Report saved:", report_path)


def run_attack(algorithm):

    print(f"\n===== LOCAL DICTIONARY ATTACK ({algorithm}) =====")

    config = ALGORITHMS[algorithm]

    # Load the previously created target for the selected algorithm
    target_data = config["load"]()

    if target_data is None:
        return

    target_hash = target_data["password_hash"]

    print("\n[+] Stored target loaded successfully.")
    print("[+] Hash algorithm:", target_data["algorithm"])

    print("\nDefault wordlist:", DEFAULT_WORDLIST)

    custom_path = input(
        "Enter custom wordlist path (Press Enter for default): "
    ).strip()

    wordlist_path = custom_path if custom_path else DEFAULT_WORDLIST

    if not Path(wordlist_path).is_file():
        print("\n[!] Wordlist does not exist.")
        return

    print("\n[+] Starting local dictionary experiment...")

    # The attack engine receives only the target hash
    result = config["attack"](target_hash, wordlist_path)

    if result is None:
        print("\n[!] Experiment could not be completed.")
        return

    print("\n===== ATTACK SUMMARY =====")

    print(
        "[+] Result:",
        "PASSWORD FOUND" if result["success"]
        else "PASSWORD NOT FOUND"
    )

    print("[+] Attempts:", result["attempts"])

    print(
        "[+] Execution Time:",
        round(result["elapsed_time"], 6),
        "seconds"
    )

    print(
        "[+] Processing Speed:",
        round(result["speed"], 2),
        "candidates/second"
    )

    # Generate a report for both successful and unsuccessful attacks
    save_report(target_data["algorithm"], target_hash, result)


def generate_hash():

    print("\n===== PASSWORD HASH GENERATOR =====")
    print("[1] SHA-256")
    print("[2] Argon2id")

    algo_choice = input("\nSelect hash algorithm (1-2): ").strip()

    if algo_choice == "1":
        algorithm = "SHA-256"
    elif algo_choice == "2":
        algorithm = "Argon2id"
    else:
        print("\n[!] Invalid algorithm option.")
        return

    password = getpass("\nEnter a test password: ")

    if not password:
        print("\n[!] Password cannot be empty.")
        return

    generated_hash = ALGORITHMS[algorithm]["hash"](password)

    print(f"\n[+] Generated {algorithm} Hash:")
    print(generated_hash)


def main():

    while True:

        display_banner()
        display_menu()

        choice = input("Select an option (1-6): ").strip()

        if choice == "1":

            create_target()

        elif choice == "2":

            create_argon2_target()

        elif choice == "3":

            run_attack("SHA-256")

        elif choice == "4":

            run_attack("Argon2id")

        elif choice == "5":

            generate_hash()

        elif choice == "6":

            print("\nExiting Dictionary Attack Simulator...")
            print("Thank you for using the application.")
            break

        else:

            print("\n[!] Invalid option.")

        input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\n\n[!] Application interrupted.")
