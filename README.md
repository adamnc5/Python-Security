# Python Security Practice

Small scripts I wrote while learning Python, coming from Java.

## Scripts

| File | What it does |
|---|---|
| `password_generator.py` | Generates a random password (8+ characters) using the `secrets` module |
| `login_attempt.py` | Login prompt that stops after 3 failed attempts (demo credentials only) |
| `failed_login_counter.py` | Reads a log file and lists IPs with 5 or more failed logins |

`logins.txt` contains fake sample data for testing the counter.

## How to run

Requires Python 3. No extra packages needed.

    python password_generator.py

Swap in another file name to run a different script.

## What I practiced

Functions, loops, input validation, error handling, file reading and dictionaries.
