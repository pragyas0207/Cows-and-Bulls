# Cows and Bulls Game (Python)

Welcome to the Cows and Bulls game implemented in Python!
This is a simple command-line game where you try to guess a secret number with unique digits.
The game tells you how many digits are correct and in the right position (Bulls), and how many are correct but in the wrong position (Cows).


# How to Play

Choose the number of digits (3, 4, or 5).

Guess the secret number with unique digits.

The game will give you feedback in terms of Cows and Bulls:

Bull: Correct digit in the correct place.

Cow: Correct digit but in the wrong place.

Keep guessing until you get all digits right (all Bulls).

The game shows the number of attempts you took.


# Features

Supports 3, 4, or 5 digit secret numbers.

Ensures all digits in the secret number are unique.

Validates user input length and uniqueness of digits.

Provides cows and bulls count after each guess.

Counts and displays total attempts taken to guess correctly.

# Requirements

Python 3.x (tested on Python 3.7+)

# How To Run
Save the code in a file, e.g. cows_and_bulls.py.

Open your terminal or command prompt.

Run the script:   **python cows_and_bulls.py**

# Code Structure

create_num(n): Generates a random unique n-digit secret number.

cows_bulls(hidden, guess, n): Calculates cows and bulls count.

Main loop handles user input, validation, and game progression.

# Future Improvements

Add option to play again without restarting.

Limit number of attempts for extra challenge.

Add hints after certain tries.

Build a graphical user interface (GUI) version.

# Author

Created as a beginner Python project.



