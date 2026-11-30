import os
from getpass import getpass
from pathlib import Path
from datetime import datetime

from hashing import hash_password
from dictionary_attack import dictionary_attack


DEFAULT_WORDLIST = Path("wordlist/passwords.txt")
REPORT_DIR = Path("reports")


def display_banner():

    os.system("clear")

    print("=" * 60)
    print("          DICTIONARY PASSWORD ATTACK SIMULATOR")
    print("=" * 60)
    print("          Cybersecurity Assessment Project")
    print("          Python | Linux | SHA-256")
    print("=" * 60)


def display_menu():

    print("\n[1] Run Dictionary Attack")
    print("[2] Generate SHA-256 Hash")
    print("[3] Exit")

    print("\n" + "-" * 60)


def save_report(target_hash, result):

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_path = REPORT_DIR / f"attack_report_{timestamp}.txt"

    status = "PASSWORD FOUND" if result["success"] else "PASSWORD NOT FOUND"

    report_content = f"""
=============================================
       DICTIONARY ATTACK EXPERIMENT REPORT
=============================================

Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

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


def run_attack():

    print("\n===== LOCAL DICTIONARY ATTACK =====")

    test_password = getpass("\nEnter your lab test password: ")

    if not test_password:
        print("\n[!] Password cannot be empty.")
        return

    print("\nDefault wordlist:", DEFAULT_WORDLIST)

    custom_path = input(
        "Enter custom wordlist path (Press Enter for default): "
    ).strip()

    wordlist_path = custom_path if custom_path else DEFAULT_WORDLIST

    if not Path(wordlist_path).is_file():
        print("\n[!] Wordlist does not exist.")
        return

    target_hash = hash_password(test_password)

    print("\n[+] Target hash generated successfully.")
    print("[+] Starting local dictionary experiment...")

    result = dictionary_attack(target_hash, wordlist_path)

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

    save_report(target_hash, result)


def generate_hash():

    print("\n===== SHA-256 HASH GENERATOR =====")

    password = getpass("\nEnter a test password: ")

    if not password:
        print("\n[!] Password cannot be empty.")
        return

    generated_hash = hash_password(password)

    print("\n[+] Generated SHA-256 Hash:")
    print(generated_hash)


def main():

    while True:

        display_banner()
        display_menu()

        choice = input("Select an option (1-3): ").strip()

        if choice == "1":

            run_attack()

        elif choice == "2":

            generate_hash()

        elif choice == "3":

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
