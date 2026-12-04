import random

DIFFICULTIES = {
    "1": {"name": "Easy", "max_number": 50, "max_attempts": 10},
    "2": {"name": "Medium", "max_number": 100, "max_attempts": 7},
    "3": {"name": "Hard", "max_number": 500, "max_attempts": 9},
}


def choose_difficulty() -> dict:
    print("\nSelect a difficulty level:")
    for key, level in DIFFICULTIES.items():
        print(
            f"  {key}. {level['name']} "
            f"(1-{level['max_number']}, {level['max_attempts']} tries)"
        )

    while True:
        choice = input("Enter 1, 2, or 3: ").strip()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Invalid choice. Please enter 1, 2, or 3.")


def get_guess(max_number: int) -> int:
    while True:
        raw = input(f"Enter your guess (1-{max_number}): ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 1 <= guess <= max_number:
            return guess
        print(f"Out of range! Pick a number between 1 and {max_number}.")


def play_round(best_scores: dict) -> None:
    level = choose_difficulty()
    secret = random.randint(1, level["max_number"])
    attempts_left = level["max_attempts"]
    attempts_used = 0

    print(
        f"\nStarting {level['name']} mode! "
        f"I picked a number between 1 and {level['max_number']}. "
        f"You have {attempts_left} tries."
    )

    while attempts_left > 0:
        guess = get_guess(level["max_number"])
        attempts_used += 1
        attempts_left -= 1

        if guess == secret:
            print(
                f"Correct! You guessed {secret} in "
                f"{attempts_used} of {level['max_attempts']} tries."
            )
            level_name = level["name"]
            previous_best = best_scores.get(level_name)
            if previous_best is None or attempts_used < previous_best:
                best_scores[level_name] = attempts_used
                print(f"New best score for {level_name}: {attempts_used} tries!")
            else:
                print(f"Best score for {level_name}: {previous_best} tries.")
            return

        hint = "Too high!" if guess > secret else "Too low!"
        print(f"{hint} Tries remaining: {attempts_left}")

    print(f"Out of tries! The secret number was {secret}.")


def main() -> None:
    best_scores = {}
    print("=== NUMBER GUESSING GAME ===")

    while True:
        play_round(best_scores)

        if best_scores:
            print("\nBest Scores (fewest tries):")
            for name, tries in best_scores.items():
                print(f"  {name}: {tries} tries")

        again = input("\nPlay another round? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()