"""Number guessing game and text-file word counter."""
from pathlib import Path
import random
from collections import Counter

def guessing_game():
    secret = random.randint(1, 100)
    attempts = 0
    print("\nGuess a number from 1 to 100.")
    while True:
        raw = input("Your guess (q to quit): ").strip()
        if raw.lower() == "q":
            print(f"The number was {secret}."); return
        try:
            guess = int(raw)
            if not 1 <= guess <= 100:
                print("Enter a number between 1 and 100."); continue
        except ValueError:
            print("Enter a whole number."); continue
        attempts += 1
        if guess < secret: print("Too low!")
        elif guess > secret: print("Too high!")
        else:
            print(f"Correct! You won in {attempts} attempt(s)."); return

def word_counter():
    raw_path = input("Text file path: ").strip().strip('"')
    path = Path(raw_path)
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("File not found."); return
    except OSError as exc:
        print(f"Could not read file: {exc}"); return
    words = text.split()
    frequencies = Counter(w.strip(".,!?;:()[]{}\"'").lower() for w in words)
    frequencies = Counter({k: v for k, v in frequencies.items() if k})
    print(f"Words: {len(words)}")
    print(f"Characters (including spaces): {len(text)}")
    print("Most common words:")
    for word, count in frequencies.most_common(10):
        print(f"  {word}: {count}")

def main():
    while True:
        print("\n=== Number Guessing Game & Word Counter ===")
        print("1. Guessing game  2. Count words in a file  0. Exit")
        choice = input("Select: ").strip()
        if choice == "1": guessing_game()
        elif choice == "2": word_counter()
        elif choice == "0": break
        else: print("Invalid choice.")
if __name__ == "__main__":
    main()
