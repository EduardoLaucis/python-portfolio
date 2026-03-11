"""
Number Guessing Game — guess a secret number with hints and a score system.

Usage:
    python guess_number.py
    python guess_number.py --difficulty hard
"""

import argparse
import random

DIFFICULTIES = {
    "easy":   {"range": (1, 50),   "attempts": 10},
    "medium": {"range": (1, 100),  "attempts": 7},
    "hard":   {"range": (1, 200),  "attempts": 5},
}


def calculate_score(attempts_used: int, max_attempts: int, number_range: tuple) -> int:
    range_size = number_range[1] - number_range[0]
    base = 1000
    penalty = (attempts_used - 1) * (base // max_attempts)
    bonus = range_size // 10
    return max(0, base - penalty + bonus)


def play(difficulty: str = "medium"):
    config = DIFFICULTIES[difficulty]
    low, high = config["range"]
    max_attempts = config["attempts"]
    secret = random.randint(low, high)

    print(f"\n{'='*40}")
    print(f"  Number Guessing Game  |  {difficulty.upper()}")
    print(f"  Range: {low}–{high}  |  Attempts: {max_attempts}")
    print(f"{'='*40}\n")

    for attempt in range(1, max_attempts + 1):
        remaining = max_attempts - attempt + 1
        try:
            guess = int(input(f"[{attempt}/{max_attempts}] Your guess ({remaining} left): "))
        except ValueError:
            print("  Please enter a valid integer.\n")
            continue
        except (EOFError, KeyboardInterrupt):
            print(f"\n  Game aborted. The number was {secret}.")
            return

        if guess == secret:
            score = calculate_score(attempt, max_attempts, (low, high))
            print(f"\n  Correct! The number was {secret}.")
            print(f"  You got it in {attempt} attempt(s). Score: {score}\n")
            return
        elif guess < secret:
            gap = secret - guess
            hint = "much higher" if gap > (high - low) // 4 else "a bit higher"
            print(f"  Too low! Go {hint}.\n")
        else:
            gap = guess - secret
            hint = "much lower" if gap > (high - low) // 4 else "a bit lower"
            print(f"  Too high! Go {hint}.\n")

    print(f"\n  Out of attempts! The number was {secret}. Better luck next time!\n")


def main():
    parser = argparse.ArgumentParser(description="Number Guessing Game")
    parser.add_argument(
        "--difficulty",
        choices=list(DIFFICULTIES.keys()),
        default="medium",
        help="Game difficulty (default: medium)",
    )
    args = parser.parse_args()

    while True:
        play(args.difficulty)
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
