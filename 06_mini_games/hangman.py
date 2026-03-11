"""
Hangman — classic word guessing game with ASCII art.

Usage:
    python hangman.py
    python hangman.py --category animals
"""

import argparse
import random

WORD_BANK = {
    "programming": [
        "python", "variable", "function", "recursion", "algorithm",
        "iterator", "decorator", "exception", "inheritance", "polymorphism",
    ],
    "animals": [
        "elephant", "crocodile", "flamingo", "chimpanzee", "platypus",
        "rhinoceros", "orangutan", "wolverine", "chameleon", "albatross",
    ],
    "science": [
        "gravity", "electron", "molecule", "hypothesis", "chromosome",
        "telescope", "neutron", "atmosphere", "supernova", "photosynthesis",
    ],
}

HANGMAN_STAGES = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========""",
]


def display_state(word: str, guessed: set, wrong: set, category: str):
    stage = HANGMAN_STAGES[min(len(wrong), len(HANGMAN_STAGES) - 1)]
    print(stage)
    masked = " ".join(c if c in guessed else "_" for c in word)
    print(f"\n  Word ({category}): {masked}")
    print(f"  Wrong guesses: {', '.join(sorted(wrong)) or 'none'}")
    print(f"  Remaining: {len(HANGMAN_STAGES) - 1 - len(wrong)} lives\n")


def play(category: str = "programming"):
    word = random.choice(WORD_BANK[category])
    guessed: set = set()
    wrong: set = set()
    max_wrong = len(HANGMAN_STAGES) - 1

    print(f"\n{'='*40}")
    print(f"  HANGMAN  |  Category: {category.upper()}")
    print(f"{'='*40}")

    while True:
        display_state(word, guessed, wrong, category)

        if all(c in guessed for c in word):
            print(f"  You won! The word was: {word}\n")
            return True

        if len(wrong) >= max_wrong:
            print(HANGMAN_STAGES[-1])
            print(f"  Game over! The word was: {word}\n")
            return False

        try:
            raw = input("  Guess a letter: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print(f"\n  Game aborted. The word was: {word}.")
            return False

        if len(raw) != 1 or not raw.isalpha():
            print("  Enter a single letter.\n")
            continue

        if raw in guessed or raw in wrong:
            print(f"  You already guessed '{raw}'.\n")
            continue

        if raw in word:
            guessed.add(raw)
            print(f"  Good guess!\n")
        else:
            wrong.add(raw)
            print(f"  '{raw}' is not in the word.\n")


def main():
    parser = argparse.ArgumentParser(description="Play Hangman")
    parser.add_argument(
        "--category",
        choices=list(WORD_BANK.keys()),
        default="programming",
        help="Word category (default: programming)",
    )
    args = parser.parse_args()

    wins = losses = 0
    while True:
        result = play(args.category)
        if result:
            wins += 1
        else:
            losses += 1
        print(f"  Score  —  Wins: {wins}  |  Losses: {losses}")
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
