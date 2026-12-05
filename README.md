# Dictionary Password Attack Simulator

A Python-based cybersecurity lab project that demonstrates how a **dictionary password attack** works against locally created test targets, and compares **SHA-256** against **Argon2id**.

The project is designed for learning and controlled experimentation. It creates a test password hash, checks password candidates from a wordlist, records the result, and generates an experiment report.

> **Scope:** This project implements local, offline dictionary attacks against **SHA-256** and **Argon2id** lab targets only. It does not attempt to attack real accounts, online services, or systems you do not own or have permission to test.

---

## 1. How the project works

The application follows this flow:

```text
                 START
                   |
                   v
           Display main menu
                   |
          +--------+--------+
          |        |        |
          v        v        v
      Create     Run      Generate
      target    attack      hash
    (SHA-256 / (SHA-256 / (SHA-256 /
     Argon2id)  Argon2id)  Argon2id)
          |        |
          v        v
    Read test   Load saved
    password    target hash
          |        |
          v        v
     Hash via   Load wordlist
     selected      |
     algorithm     v
          |     Read candidates
          v        one by one
    Save hash      |
    in JSON        v
    target file  Verify candidate
                 against target hash
                   |
             +-----+-----+
             |           |
             v           v
        Match found   No match
             |           |
             +-----+-----+
                   |
                   v
           Show attack result
                   |
                   v
           Generate text report
                   |
                   v
                  END
```

### In simple terms

1. **Create a lab target:** You choose **SHA-256** or **Argon2id** and enter a test password. The application converts it into a hash and saves only the hash (not the original password) in `targets/lab_target.json` (SHA-256) or `targets/argon2_lab_target.json` (Argon2id).
2. **Run the dictionary attack:** The application loads the saved target hash for the selected algorithm and reads candidate passwords from the selected wordlist.
3. **Test candidates:**
   - For **SHA-256**, each candidate is hashed with SHA-256 and compared against the stored hash.
   - For **Argon2id**, each candidate is verified against the stored `$argon2id$...` hash string using the salt and cost parameters embedded inside it.
4. **Show the result:** If a candidate matches, the application reports that the password was found. Otherwise, it reports that no match was found in the wordlist.
5. **Save a report:** The application records the algorithm, target hash, wordlist, result, number of attempts, execution time, and processing speed in `reports/`.

---

## 2. Project structure

```text
Dictionary-Password-Attack/
│
├── src/
│   ├── main.py
│   ├── hashing.py
│   ├── dictionary_attack.py
│   ├── target_manager.py
│   ├── argon2_hashing.py
│   ├── argon2_dictionary_attack.py
│   └── argon2_target_manager.py
│
├── wordlist/
│   └── passwords.txt
│
├── targets/
│   ├── lab_target.json
│   └── argon2_lab_target.json
│
├── reports/
│   └── attack_report_*.txt
│
├── requirements.txt
├── README.md
├── .gitignore
└── venv/
```

| File / folder | Responsibility |
|---|---|
| `src/main.py` | Main application, menu, user input, attack coordination, and report generation |
| `src/hashing.py` | Generates unsalted SHA-256 hashes from password strings |
| `src/dictionary_attack.py` | Runs the SHA-256 dictionary attack and measures performance |
| `src/target_manager.py` | Creates and loads the local SHA-256 lab target (`targets/lab_target.json`) |
| `src/argon2_hashing.py` | Generates and verifies salted Argon2id hashes via `argon2-cffi` |
| `src/argon2_dictionary_attack.py` | Runs the Argon2id dictionary attack and measures performance |
| `src/argon2_target_manager.py` | Creates and loads the local Argon2id lab target (`targets/argon2_lab_target.json`) |
| `wordlist/passwords.txt` | Contains the candidate passwords used by the dictionary attack |
| `targets/lab_target.json` | Stores the SHA-256 lab target hash and metadata |
| `targets/argon2_lab_target.json` | Stores the Argon2id lab target hash and metadata |
| `reports/` | Stores text reports generated after attack experiments |
| `requirements.txt` | Lists Python dependencies (`argon2-cffi`, etc.) |
| `.gitignore` | Excludes virtual-environment files, caches, and target JSON files |

---

## 3. What each Python module does

### `main.py` — Application controller

This is the entry point of the application. It:

- Displays the main menu for both SHA-256 and Argon2id workflows.
- Lets the user create SHA-256 or Argon2id lab targets.
- Starts SHA-256 or Argon2id dictionary attacks.
- Provides a password hash generator for both algorithms.
- Displays attack statistics and saves an experiment report.

Always run the application from the **project root** so `targets/`, `wordlist/`, and `reports/` resolve in the root directory:

```bash
python3 src/main.py
```

### `hashing.py` & `argon2_hashing.py` — Hashing & verification

- `hashing.py` uses Python's built-in `hashlib` library to generate a 64-character hexadecimal **SHA-256** digest. The same input always produces the same hash.
- `argon2_hashing.py` uses `argon2.PasswordHasher()` from `argon2-cffi` to generate and verify salted, memory-hard **Argon2id** hashes (`$argon2id$...`). Because Argon2id uses a fresh random salt each time, `verify_password_argon2()` verifies candidates using the salt and parameters embedded in the stored hash.

### `target_manager.py` & `argon2_target_manager.py` — Lab target management

Both modules:

- Accept a test password using hidden terminal input (`getpass`).
- Hash the password using the corresponding algorithm.
- Save the hash and metadata as JSON (`targets/lab_target.json` or `targets/argon2_lab_target.json`).
- Set restrictive file permissions (`0o600` on Unix systems).
- Load and validate the target before an attack.

The original password is never written to any target JSON file.

### `dictionary_attack.py` & `argon2_dictionary_attack.py` — Attack engines

Both modules perform the offline dictionary attack:

1. Open the selected wordlist.
2. Read candidate passwords line by line.
3. Hash/verify each candidate against the target hash.
4. Stop when a match is found or the wordlist is exhausted.
5. Return the result, attempt count, elapsed time, and candidate-processing speed.

The attack is limited to candidates present in the selected wordlist. If the password is absent from that list, it will not be found.

---

## 4. Installation and setup

### Requirements

- Windows, Linux (e.g. Kali Linux), or macOS
- Python 3
- `pip`
- A terminal

### Step 1 — Open the project root directory

```bash
cd Dictionary-Password-Attack
```

### Step 2 — Create and activate a virtual environment

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Your terminal should show `(venv)` when it is active.

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Run the application

**Linux / macOS:**

```bash
python3 src/main.py
```

**Windows (PowerShell):**

```powershell
python src/main.py
```

---

## 5. Using the application

The main menu provides these options:

```text
[1] Create SHA-256 Lab Target
[2] Create Argon2id Lab Target
[3] Run SHA-256 Dictionary Attack
[4] Run Argon2id Dictionary Attack
[5] Generate Password Hash (SHA-256 / Argon2id)
[6] Exit
```

### Experiment A — Password found (SHA-256 or Argon2id)

1. Select option `1` (SHA-256) or `2` (Argon2id).
2. Enter a test password that is present in `wordlist/passwords.txt`, such as `hello123`.
3. Select option `3` (SHA-256) or `4` (Argon2id) to match the target you created.
4. Press Enter to use the default wordlist.
5. Observe the candidate checks and the successful result.
6. Check the newly generated report in `reports/`.

### Experiment B — Password not found

1. Select option `1` or `2`.
2. Enter a test password that is not present in the wordlist, for example `LabOnly-NotInWordlist-2026!`.
3. Select option `3` or `4`.
4. Press Enter to use the default wordlist.
5. Observe that the application exhausts the candidate list without finding a match.
6. Check the report in `reports/`.

### Experiment C — Comparing SHA-256 vs. Argon2id resistance

Run the same password and wordlist against both **SHA-256** (`[1]` then `[3]`) and **Argon2id** (`[2]` then `[4]`), then compare the **Execution Time** and **Processing Speed** in `reports/`. SHA-256 tests candidates orders of magnitude faster, while Argon2id intentionally consumes time and memory per candidate to resist large-scale password guessing.

Creating a new target replaces that algorithm's JSON file (`targets/lab_target.json` or `targets/argon2_lab_target.json`).

### Use a custom wordlist

When running option `3` or `4`, enter the path to another wordlist file when prompted, or press Enter to use the default file:

```text
wordlist/passwords.txt
```

A wordlist is a text file containing one candidate password per line.

---

## 6. Understanding the experiment report

After an attack completes (whether the password is found or not), the application creates a report in the `reports/` directory.

A report contains:

- Date and time of the experiment
- Hash algorithm (`SHA-256` or `Argon2id`)
- Target hash
- Wordlist path
- Attack status (`PASSWORD FOUND` or `PASSWORD NOT FOUND`)
- Total candidates tested
- Execution time
- Candidate-processing speed

Example report fields:

```text
Hash Algorithm: Argon2id
Attack Status: PASSWORD FOUND
Total Attempts: 9
Execution Time: ... seconds
Processing Speed: ... candidates/second
```

The exact values depend on the wordlist, target password, algorithm, and machine performance.

To inspect reports on Linux:

```bash
ls -lh reports/
cat reports/attack_report_<timestamp>.txt
```

On Windows (PowerShell):

```powershell
Get-ChildItem reports\
Get-Content reports\attack_report_<timestamp>.txt
```

---

## 7. Important concepts

**Password candidate:** A possible password read from the wordlist.

**Hash:** A fixed-length or encoded one-way output produced by a hash function.

**Salt:** Random data mixed into a password before hashing (used by Argon2id) so identical passwords produce completely different hashes.

**Dictionary attack:** An attack that tests likely password candidates from a prepared list instead of trying every possible character combination.

**Target hash:** The stored hash against which candidate passwords are tested.

**Attempts:** The number of candidates tested before a match is found or the wordlist is exhausted.

**Processing speed:** The number of candidates tested per second during the experiment.

---

## 8. Current limitations

- The attack can only discover a password if its exact value appears in the selected wordlist.
- The application is a local educational simulator, not an online password-cracking tool.
- SHA-256 is included strictly for educational comparison — it is a fast, general-purpose hash function, not a secure password-storage algorithm. Real applications should use dedicated password-hashing algorithms such as **Argon2id**, **scrypt**, or **bcrypt** with appropriate cost parameters.

---

## 9. Safety and responsible use

Use this project only with passwords and target files created for your own local lab, or with explicit authorization from the system owner.

Do not use it to access accounts, crack passwords, or test systems without permission.
