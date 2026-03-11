# Password Generator

Generates cryptographically strong passwords using Python's `secrets` module.

## Features

- Uses `secrets` (not `random`) — suitable for security-sensitive use
- Guarantees at least one character from each enabled set
- Strength evaluator (Weak / Medium / Strong)
- Optional clipboard copy via `pyperclip`

## Usage

```bash
# Default: 1 password, 16 chars
python password_gen.py

# 5 passwords of length 24
python password_gen.py --length 24 --count 5

# No symbols
python password_gen.py --no-symbols

# Copy first result to clipboard
python password_gen.py --copy
```

## Optional dependency

```bash
pip install pyperclip  # only needed for --copy
```
