import random

def create_num(n):
    digits = ['0','1','2','3','4','5','6','7','8','9']
    random.shuffle(digits)
    return "".join(digits[:n])

def cows_bulls(hidden, guess, n):
    cows = 0
    bulls = 0
    for i in range(n):
        if guess[i] == hidden[i]:
            bulls += 1
        elif guess[i] in hidden:
            cows += 1
    return cows, bulls

attempts = 0

print("-----------   Welcome to Cows and Bulls!   -----------")
print("1. 3 digits Cows & Bulls")
print("2. 4 digits Cows & Bulls")
print("3. 5 digits Cows & Bulls")

choice = int(input("Enter your choice: "))

if choice == 1:
    n = 3
elif choice == 2:
    n = 4
elif choice == 3:
    n = 5
else:
    print("Invalid choice!")
    exit()

hidden = create_num(n)
print(f"Guess the {n} digit number (all digits are unique)")

while True:
    guess = input("Enter your guess: ")

    if len(guess) != n or not guess.isdigit():
        print(f"Enter exactly {n} digits!")
        continue

    if len(set(guess)) != n:                    #To avoid duplicate values
        print("Digits must be unique!")
        continue

    attempts += 1
    cows, bulls = cows_bulls(hidden, guess, n)
    print(f"Cows: {cows}, Bulls: {bulls}")

    if bulls == n:
        print(f"🎉 Hurray! You guessed in {attempts} attempts")
        break
