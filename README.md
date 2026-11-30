# Dictionary Password Attack Simulator

A Python-based cybersecurity lab project that demonstrates how a **dictionary password attack** works against a locally created test target.

The project is designed for learning and controlled experimentation. It creates a test password hash, checks password candidates from a wordlist, records the result, and generates an experiment report.

> **Scope:** This project currently implements a SHA-256-based dictionary attack only. It does not attempt to attack real accounts, online services, or systems you do not own or have permission to test.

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
      target    attack     SHA-256
          |        |        hash
          v        v
    Read test   Load saved
    password    target hash
          |        |
          v        v
    Generate    Load wordlist
    SHA-256         |
    hash            v
          |     Read candidates
          v        one by one
    Save hash       |
    in JSON         v
    target file  Hash each candidate
                   using SHA-256
                     |
                     v
              Compare candidate
               hash with target
                     |
             +-------+-------+
             |               |
             v               v
          Match found     No match
             |               |
             +-------+-------+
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

1. **Create a lab target:** You enter a test password. The application converts it into a SHA-256 hash and saves the hash (not the original password) in `targets/lab_target.json`.
2. **Run the dictionary attack:** The application loads that saved hash and reads candidate passwords from the selected wordlist.
3. **Test candidates:** Each candidate is hashed with SHA-256. Its hash is compared with the target hash.
4. **Show the result:** If a candidate matches, the application reports that the password was found. Otherwise, it reports that no match was found in the wordlist.
5. **Save a report:** The application records the target hash, wordlist, result, number of attempts, execution time, and processing speed in `reports/`.

---

## 2. Project structure

```text
Dictionary-Password-Attack/
│
├── src/
│   ├── main.py
│   ├── hashing.py
│   ├── dictionary_attack.py
│   └── target_manager.py
│
├── wordlist/
│   └── passwords.txt
│
├── targets/
│   └── lab_target.json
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
| `src/hashing.py` | Generates SHA-256 hashes from password strings |
| `src/dictionary_attack.py` | Reads wordlist candidates, hashes them, compares hashes, and measures performance |
| `src/target_manager.py` | Creates and loads the local lab target |
| `wordlist/passwords.txt` | Contains the candidate passwords used by the dictionary attack |
| `targets/lab_target.json` | Stores the lab target's SHA-256 hash and metadata |
| `reports/` | Stores text reports generated after attack experiments |
| `requirements.txt` | Lists Python dependencies |
| `.gitignore` | Excludes virtual-environment files and other files that should not be tracked |

---

## 3. What each Python module does

### `main.py` — Application controller

This is the entry point of the application. It:

- Displays the main menu.
- Lets the user create a lab target.
- Starts the dictionary attack.
- Provides a SHA-256 hash-generation option.
- Displays attack statistics.
- Saves an experiment report.

Run the application from the project root:

```bash
python3 src/main.py
```

### `hashing.py` — Hash generation

This module uses Python's built-in `hashlib` library to generate a SHA-256 digest.

Conceptually:

```text
Plain password
      |
      v
SHA-256 algorithm
      |
      v
64-character hexadecimal hash
```

The same input produces the same SHA-256 hash. This allows the application to compare the hash of a candidate with the stored target hash.

### `target_manager.py` — Lab target management

This module:

- Accepts a test password using hidden terminal input.
- Generates its SHA-256 hash.
- Saves the hash and metadata as JSON.
- Sets restrictive file permissions on the target file.
- Loads and validates the target before an attack.

The original password is not written to the target JSON file.

### `dictionary_attack.py` — Attack engine

This module performs the actual dictionary attack:

1. Opens the selected wordlist.
2. Reads candidate passwords.
3. Generates a SHA-256 hash for each candidate.
4. Compares each generated hash with the target hash.
5. Stops when a match is found or the wordlist is exhausted.
6. Returns the result, attempt count, elapsed time, and candidate-processing speed.

The attack is limited to candidates present in the selected wordlist. If the password is absent from that list, this implementation will not find it.

---

## 4. Installation and setup

### Requirements

- Kali Linux or another Linux environment
- Python 3
- `pip`
- A terminal

### Step 1 — Open the project directory

```bash
cd ~/Dictionary-Password-Attack
```

### Step 2 — Activate the virtual environment

If the virtual environment already exists:

```bash
source venv/bin/activate
```

Your terminal should show `(venv)` when it is active.

If you need to create it for the first time:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Run the application

```bash
python3 src/main.py
```

---

## 5. Using the application

The main menu provides these options:

```text
[1] Create Lab Target
[2] Run Dictionary Attack
[3] Generate SHA-256 Hash
[4] Exit
```

### Experiment A — Password found

1. Select option `1`.
2. Enter a test password that is present in `wordlist/passwords.txt`, such as `hello123`.
3. Select option `2`.
4. Press Enter to use the default wordlist.
5. Observe the candidate checks and the successful result.
6. Check the newly generated report in `reports/`.

### Experiment B — Password not found

1. Select option `1`.
2. Enter a test password that is not present in the wordlist, for example `LabOnly-NotInWordlist-2026!`.
3. Select option `2`.
4. Press Enter to use the default wordlist.
5. Observe that the application exhausts the candidate list without finding a match.
6. Check the report in `reports/`.

Creating a new target replaces the existing `targets/lab_target.json` file. Create a new target before each experiment.

### Use a custom wordlist

When running option `2`, enter the path to another wordlist file when prompted. Press Enter to use the default file:

```text
wordlist/passwords.txt
```

A wordlist is a text file containing one candidate password per line.

---

## 6. Understanding the experiment report

After an attack completes, the application creates a report in the `reports/` directory.

A report contains:

- Date and time of the experiment
- Hash algorithm
- Target hash
- Wordlist path
- Attack status
- Total candidates tested
- Execution time
- Candidate-processing speed

Example report fields:

```text
Hash Algorithm: SHA-256
Attack Status: PASSWORD FOUND
Total Attempts: 7
Execution Time: ...
Processing Speed: ... candidates/second
```

The exact values depend on the wordlist, target password, and machine performance.

To list reports:

```bash
ls -lh reports/
```

To inspect a report:

```bash
cat reports/attack_report_<timestamp>.txt
```

---

## 7. Important concepts

**Password candidate:** A possible password read from the wordlist.

**Hash:** A fixed-length output produced by a hash function. This project uses SHA-256.

**Dictionary attack:** An attack that tests likely password candidates from a prepared list instead of trying every possible character combination.

**Target hash:** The hash against which candidate hashes are compared.

**Attempts:** The number of candidates tested before a match is found or the wordlist is exhausted.

**Processing speed:** The number of candidates tested per second during the experiment.

---

## 8. Current limitations

- The attack can only discover a password if its exact value appears in the selected wordlist.
- The current target format and attack engine use SHA-256.
- The application is a local educational simulator, not an online password-cracking tool.
- SHA-256 is a general-purpose hash function, not a password-storage algorithm. Real applications should use password-hashing schemes designed to resist guessing, such as Argon2id, scrypt, or bcrypt, with appropriate parameters.

---

## 9. Safety and responsible use

Use this project only with passwords and target files created for your own local lab, or with explicit authorization from the system owner.

Do not use it to access accounts, crack passwords, or test systems without permission.

---

## 10. Future improvement

A planned learning experiment is to compare the cost of checking dictionary candidates against:

- SHA-256
- Argon2

This comparison will help demonstrate why dedicated password-hashing algorithms make large-scale password guessing more expensive. It is an evaluation of password-hashing resistance, not a separate attack mode.
