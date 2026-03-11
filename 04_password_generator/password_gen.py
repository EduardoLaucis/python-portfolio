"""
Secure Password Generator — generates cryptographically strong passwords.

Usage:
    python password_gen.py
    python password_gen.py --length 20 --count 5
    python password_gen.py --no-symbols --no-digits
    python password_gen.py --length 16 --count 3 --copy
"""

import argparse
import secrets
import string


def generate_password(
    length: int = 16,
    use_upper: bool = True,
    use_lower: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
) -> str:
    if not any([use_upper, use_lower, use_digits, use_symbols]):
        raise ValueError("At least one character set must be enabled.")

    charset = ""
    required = []

    if use_upper:
        charset += string.ascii_uppercase
        required.append(secrets.choice(string.ascii_uppercase))
    if use_lower:
        charset += string.ascii_lowercase
        required.append(secrets.choice(string.ascii_lowercase))
    if use_digits:
        charset += string.digits
        required.append(secrets.choice(string.digits))
    if use_symbols:
        symbols = "!@#$%^&*()-_=+[]{}|;:,.<>?"
        charset += symbols
        required.append(secrets.choice(symbols))

    if length < len(required):
        raise ValueError(f"Password length must be at least {len(required)} with these settings.")

    remaining = [secrets.choice(charset) for _ in range(length - len(required))]
    password_chars = required + remaining
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def evaluate_strength(password: str) -> str:
    score = 0
    if len(password) >= 12:
        score += 1
    if len(password) >= 16:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Medium"
    return "Strong"


def main():
    parser = argparse.ArgumentParser(description="Generate secure passwords.")
    parser.add_argument("--length", type=int, default=16, help="Password length (default: 16)")
    parser.add_argument("--count", type=int, default=1, help="Number of passwords to generate")
    parser.add_argument("--no-upper", action="store_true", help="Exclude uppercase letters")
    parser.add_argument("--no-lower", action="store_true", help="Exclude lowercase letters")
    parser.add_argument("--no-digits", action="store_true", help="Exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="Exclude symbols")
    parser.add_argument("--copy", action="store_true", help="Copy the first password to clipboard")
    args = parser.parse_args()

    passwords = []
    for i in range(args.count):
        pwd = generate_password(
            length=args.length,
            use_upper=not args.no_upper,
            use_lower=not args.no_lower,
            use_digits=not args.no_digits,
            use_symbols=not args.no_symbols,
        )
        strength = evaluate_strength(pwd)
        passwords.append(pwd)
        label = f"#{i + 1} " if args.count > 1 else ""
        print(f"{label}{pwd}  [{strength}]")

    if args.copy and passwords:
        try:
            import pyperclip
            pyperclip.copy(passwords[0])
            print("\n[✓] First password copied to clipboard.")
        except ImportError:
            print("\n[!] Install pyperclip to use --copy: pip install pyperclip")


if __name__ == "__main__":
    main()
