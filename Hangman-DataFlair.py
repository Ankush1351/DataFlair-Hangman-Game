# ==========================================
#        ADVANCED STYLISH HANGMAN GAME
# ==========================================

import random
import time
import os

# ----------- COLORS -----------
class C:
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    MAGENTA = "\033[95m"
    BOLD = "\033[1m"
    END = "\033[0m"

# ----------- WORDS + HINTS -----------
words_with_hints = {
    "january": "First month of the year",
    "border": "Line between two countries",
    "image": "Another word for picture",
    "film": "You watch it in cinema",
    "promise": "A commitment",
    "kids": "Young children",
    "lungs": "Used for breathing",
    "doll": "Toy that looks like a human",
    "rhyme": "Words that sound similar",
    "damage": "Physical harm",
    "plants": "They grow in soil"
}

# ----------- HANGMAN STAGES (8 Attempts) -----------
stages = [
"""
   _______
  |       |
  |
  |
  |
  |
  |
__|__
""",
"""
   _______
  |       |
  |       O
  |
  |
  |
  |
__|__
""",
"""
   _______
  |       |
  |       O
  |       |
  |
  |
  |
__|__
""",
"""
   _______
  |       |
  |       O
  |      /|
  |
  |
  |
__|__
""",
"""
   _______
  |       |
  |       O
  |      /|\\
  |
  |
  |
__|__
""",
"""
   _______
  |       |
  |       O
  |      /|\\
  |      /
  |
  |
__|__
""",
"""
   _______
  |       |
  |       O
  |      /|\\
  |      / \\
  |
  |
__|__
""",
"""
   _______
  |       |
  |      (X)
  |      /|\\
  |      / \\
  |
  |
__|__
"""
]

# ----------- MAIN GAME FUNCTION -----------
def main():

    os.system("cls" if os.name == "nt" else "clear")

    print(C.CYAN + C.BOLD)
    print("====================================")
    print("      WELCOME TO HANGMAN GAME")
    print("====================================")
    print(C.END)

    name = input("Enter your name: ")
    print(C.YELLOW + f"\nHello {name}! Best of Luck 🤞\n" + C.END)
    time.sleep(1)

    word = random.choice(list(words_with_hints.keys()))
    hint = words_with_hints[word]

    display = ["_"] * len(word)
    guessed_letters = []
    attempts = 0
    max_attempts = 8

    # ----------- GAME LOOP -----------
    while attempts < max_attempts and "_" in display:

        print(C.MAGENTA + stages[attempts] + C.END)
        print(C.CYAN + "Word: " + " ".join(display) + C.END)
        print(C.YELLOW + f"Attempts Left: {max_attempts - attempts}" + C.END)

        if attempts >= 3:
            print(C.GREEN + f"Hint: {hint}" + C.END)

        guess = input("\nEnter a letter: ").lower().strip()

        if not guess.isalpha() or len(guess) != 1:
            print(C.RED + "Invalid input! Enter single letter only.\n" + C.END)
            continue

        if guess in guessed_letters:
            print(C.YELLOW + "You already guessed that letter!\n" + C.END)
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(C.GREEN + "Correct Guess! ✅\n" + C.END)
            for i in range(len(word)):
                if word[i] == guess:
                    display[i] = guess
        else:
            print(C.RED + "Wrong Guess! ❌\n" + C.END)
            attempts += 1

        time.sleep(1)
        os.system("cls" if os.name == "nt" else "clear")

    # ----------- RESULT -----------
    if "_" not in display:
        print(C.GREEN + C.BOLD + "🎉 CONGRATULATIONS! YOU WON! 🎉" + C.END)
    else:
        print(C.RED + stages[7] + C.END)
        print(C.RED + C.BOLD + "\n💀 GAME OVER! YOU LOST! 💀" + C.END)
        print(C.YELLOW + f"The word was: {word}" + C.END)

    # ----------- PLAY AGAIN -----------
    again = input("\nDo you want to play again? (y/n): ").lower()
    if again == "y":
        main()
    else:
        print(C.CYAN + "\nThanks For Playing! 👋" + C.END)


# ----------- START GAME -----------
main()