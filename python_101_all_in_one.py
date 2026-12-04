# Python 101 demo script
# Run with: python python_101_all_in_one.py

import random
from datetime import date


# 1. Basic printing
def hello_world():
    print("Hello, World!")
    print("Welcome to Python 101")


# 2. Storing data and doing math
def variables_and_types():
    name = "Dennis"
    age = 24
    height = 1.72
    is_learning = True

    print("Name:", name, type(name))
    print("Age:", age, type(age))
    print("Height:", height, type(height))
    print("Learning Python:", is_learning, type(is_learning))

    a = 10
    b = 3
    print("\nMath with 10 and 3:")
    print("Add:", a + b)
    print("Subtract:", a - b)
    print("Multiply:", a * b)
    print("Divide:", a / b)
    print("Floor divide:", a // b)
    print("Remainder:", a % b)
    print("Power:", a ** b)
    print(f"\n{name} is {age} years old and {height}m tall.")


# 3. Getting input from the user
def user_input():
    name = input("What is your name? ")
    year_born = int(input("What year were you born? "))
    age = date.today().year - year_born
    print(f"Nice to meet you, {name}! You are about {age} years old.")


# 4. Making decisions with if/else
def conditionals():
    score = int(input("Enter your exam score (0-100): "))
    if score < 0 or score > 100:
        print("Invalid score. Stick to 0 - 100.")
    elif score >= 80:
        print("Grade: A - Excellent!")
    elif score >= 60:
        print("Grade: B - Good job!")
    elif score >= 40:
        print("Grade: C - You passed.")
    else:
        print("Grade: F - Keep practising.")


# 5. Repeating actions with for and while loops
def loops():
    for i in range(1, 6):
        print("Count:", i)

    print()
    for fruit in ["mango", "banana", "pineapple"]:
        print("I like", fruit)

    print()
    n = 3
    while n > 0:
        print("Countdown:", n)
        n -= 1
    print("Go!\n")

    for i in range(1, 11):
        print(f"7 x {i} = {7 * i}")


# 6. Writing reusable functions
def greet(name):
    return f"Hello, {name}!"


def is_even(number):
    return number % 2 == 0


def calculate_average(numbers):
    return sum(numbers) / len(numbers)


def functions():
    print(greet("Dennis"))
    print("Is 10 even?", is_even(10))
    print("Is 7 even?", is_even(7))
    scores = [68, 82, 91]
    print("Average score:", round(calculate_average(scores), 1))


# 7. Working with lists and dictionaries
def lists_and_dictionaries():
    tasks = ["design logo", "edit video", "post content"]
    tasks.append("send invoice")
    print(tasks)
    print("First task:", tasks[0])
    print("Last task:", tasks[-1])
    print("Total tasks:", len(tasks))
    tasks.remove("edit video")
    print("After removing:", tasks)

    client = {"name": "Jane", "service": "Social media management", "active": True}
    client["email"] = "jane@example.com"
    print()
    for key, value in client.items():
        print(f"{key}: {value}")

    print()
    clients = [
        {"name": "Jane", "service": "Social media"},
        {"name": "Brian", "service": "Video editing"},
    ]
    for c in clients:
        print(f"{c['name']} needs {c['service']}")


# 8. Mini project: number guessing game
def guessing_game():
    secret = random.randint(1, 20)
    attempts = 0
    print("I'm thinking of a number between 1 and 20.")
    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Numbers only please.")
            continue
        attempts += 1
        if guess < secret:
            print("Too low, try again.")
        elif guess > secret:
            print("Too high, try again.")
        else:
            print(f"Correct! You got it in {attempts} tries.")
            break


# Main program menu
def main():
    while True:
        print("\n=== Python 101 ===")
        print("1. Hello World")
        print("2. Variables and types")
        print("3. User input")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Functions")
        print("7. Lists and dictionaries")
        print("8. Number guessing game")
        print("0. Quit")

        choice = input("\nPick an option (0-8): ")

        if choice == "0":
            print("Goodbye, keep practising!")
            break
        elif choice == "1":
            print()
            hello_world()
        elif choice == "2":
            print()
            variables_and_types()
        elif choice == "3":
            print()
            user_input()
        elif choice == "4":
            print()
            conditionals()
        elif choice == "5":
            print()
            loops()
        elif choice == "6":
            print()
            functions()
        elif choice == "7":
            print()
            lists_and_dictionaries()
        elif choice == "8":
            print()
            guessing_game()
        else:
            print("Invalid option, pick a number from 0 to 8.")


if __name__ == "__main__":
    main()
