# PWManager

A command-line password manager written in Python. Register with a master
password, then store, view, edit, and delete per-website credentials from a
simple interactive menu.

## Features

- Master password required to log in; never stored in plaintext (PBKDF2-HMAC-SHA256,
  random salt, 200k iterations).
- New master passwords must be at least 8 characters and contain an uppercase
  letter, a lowercase letter, a digit, and a special character (enforced at
  registration by `domain/passwordpolicy.py`).
- Stored site passwords are encrypted at rest with Fernet (AES-128-CBC +
  HMAC). The encryption key is derived from your master password at login
  time and kept only in memory for the session — it is never written to disk.
- Add, view, edit, and delete credentials per website.
- SQLite storage (`pw_manager.db`, created automatically on first run).

## Requirements

- Python 3.14+ (the CLI uses `getpass.getpass`'s `echo_char` parameter, added in 3.14)
- [`cryptography`](https://pypi.org/project/cryptography/)

## Setup

```bash
pip install -r requirements.txt
python main.py
```

## Usage

Running `main.py` opens an interactive menu:

```
=== Password Manager ===
1. Login
2. Register
3. Exit
```

After logging in or registering you get a per-account menu to add, view,
edit, and delete credentials, or delete the account itself.

## Project structure

The code follows a layered architecture:

```
main.py                        Wires everything together and starts the CLI
presentation/
  cli.py                       Top-level menu: login / register / exit
  credentialscli.py            Per-account menu: add / view / edit / delete credentials
service/
  userservice.py                Thin pass-through to UserManager
  credentialsservice.py          Thin pass-through to CredentialsManager; converts domain objects to raw CLI-friendly data
domain/
  user.py                       User entity; verifies master password against its stored hash
  usermanager.py                Registration/login logic, password hashing, encryption key derivation
  passwordpolicy.py              Regex-based strength rules for new master passwords
  credentials.py                 Credentials entity
  credentialsmanager.py          Encrypts/decrypts site passwords around repository calls
  encryption.py                  PBKDF2 password hashing + Fernet key derivation/encrypt/decrypt
dal/
  database.py                    SQLite connection + schema setup
  userrepository.py               users table CRUD
  credentialsrepository.py        credentials table CRUD
  userDTO.py / credentialsDTO.py  Plain data-transfer objects for DB rows
```

Each layer only talks to the one below it: presentation → service → domain → dal.

## Running tests

```bash
pip install -r requirements-dev.txt
pytest
```

Tests live under `tests/`, mirroring the structure above, and run against an
in-memory SQLite database — no `pw_manager.db` state is touched.

## Security notes

- The master password is hashed with PBKDF2-HMAC-SHA256 (random 16-byte salt,
  200,000 iterations) before being stored; the plaintext is never persisted.
- Site credential passwords are encrypted with Fernet using a key derived
  from your master password (SHA-256 → base64). This derivation is
  deterministic but unsalted, so the same master password always yields the
  same encryption key — this is what lets your credentials be decrypted
  again on your next login.
- There is no password-recovery mechanism: if you forget your master
  password, previously stored site credentials cannot be decrypted.
