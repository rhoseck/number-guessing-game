#!/usr/bin/env python3
"""Simple Number Guessing Game (CLI).

Features:
 - Random number between 1 and 100
 - Difficulty selection: easy (10), medium (5), hard (3)
 - Guess loop with higher/lower feedback
 - Play again loop
 - Timer per round
 - Simple hint system (parity/divisibility/range after a few wrong guesses)
 - High-score persistence in high_scores.json
"""
import json
import random
import time
from pathlib import Path

HERE = Path(__file__).parent
HIGH_SCORE_FILE = HERE / "high_scores.json"


def load_high_scores():
    if not HIGH_SCORE_FILE.exists():
        return {}
    try:
        return json.loads(HIGH_SCORE_FILE.read_text())
    except Exception:
        return {}


def save_high_scores(data):
    try:
        HIGH_SCORE_FILE.write_text(json.dumps(data, indent=2))
    except Exception:
        pass


def select_difficulty():
    difficulties = {"1": ("Easy", 10), "2": ("Medium", 5), "3": ("Hard", 3)}
    print("\nPlease select the difficulty level:")
    print("1. Easy (10 chances)")
    print("2. Medium (5 chances)")
    print("3. Hard (3 chances)")
    while True:
        choice = input("\nEnter your choice (1/2/3): ").strip()
        if choice in difficulties:
            name, attempts = difficulties[choice]
            print(f"\nGreat! You have selected the {name} difficulty level.")
            print("Let's start the game!\n")
            return name, attempts
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def give_hint(secret, wrong_guesses):
    # Provide progressively more helpful hints depending on how many wrong guesses
    if wrong_guesses == 1:
        # parity
        return f"Hint: The number is {'even' if secret % 2 == 0 else 'odd'}."
    if wrong_guesses == 2:
        # small divisors
        for p in (3, 5, 7):
            if secret % p == 0:
                return f"Hint: The number is divisible by {p}."
        return "Hint: The number is not divisible by 3, 5 or 7."
    if wrong_guesses >= 3:
        # range hint
        low = max(1, secret - 10)
        high = min(100, secret + 10)
        return f"Hint: The number is between {low} and {high}."
    return ""


def play_round(high_scores):
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    difficulty_name, max_attempts = select_difficulty()

    secret = random.randint(1, 100)
    attempts = 0
    start_time = time.time()
    wrong_count = 0

    while attempts < max_attempts:
        attempts += 1
        while True:
            guess_str = input("Enter your guess: ").strip()
            if not guess_str:
                print("Please enter a number between 1 and 100.")
                continue
            try:
                guess = int(guess_str)
                if 1 <= guess <= 100:
                    break
                else:
                    print("Your guess must be between 1 and 100.")
            except ValueError:
                print("Invalid input. Please enter an integer.")

        if guess == secret:
            elapsed = time.time() - start_time
            print(f"\nCongratulations! You guessed the correct number in {attempts} attempts.")
            print(f"Time taken: {elapsed:.2f} seconds.")
            # update high score
            key = difficulty_name.lower()
            prev = high_scores.get(key)
            if prev is None or attempts < prev.get("attempts", 9999):
                high_scores[key] = {"attempts": attempts, "time": round(elapsed, 2)}
                save_high_scores(high_scores)
                print("New high score for this difficulty!\n")
            else:
                print("\nYou didn't beat the high score this time.\n")
            return True

        wrong_count += 1
        if guess < secret:
            print("Incorrect! The number is greater than {}.".format(guess))
        else:
            print("Incorrect! The number is less than {}.".format(guess))

        # optionally give a hint after some wrong guesses
        if wrong_count >= 1:
            hint = give_hint(secret, wrong_count)
            if hint:
                print(hint)

        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"You have {remaining} {'chance' if remaining==1 else 'chances'} left.\n")
        else:
            print(f"\nGame over. You've used all {max_attempts} attempts.")
            print(f"The correct number was: {secret}\n")
            return False


def show_high_scores(high_scores):
    if not high_scores:
        print("No high scores yet. Be the first to set one!")
        return
    print("High Scores:")
    for diff in ("easy", "medium", "hard"):
        if diff in high_scores:
            rec = high_scores[diff]
            print(f" - {diff.title()}: {rec['attempts']} attempts, {rec['time']}s")
        else:
            print(f" - {diff.title()}: (none)")


def main():
    random.seed()
    high_scores = load_high_scores()

    while True:
        show_high_scores(high_scores)
        won = play_round(high_scores)
        again = input("Do you want to play again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Thanks for playing — goodbye!")
            break


if __name__ == "__main__":
    main()
