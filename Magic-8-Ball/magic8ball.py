print("==============================")
print("      WELCOME TO MAGIC 8-BALL")
print("==============================")

name = input("Enter your name: ")

print("Hello,", name)
print("Welcome to the game!")

import random

answers = [
    "Absolutely!",
    "Definitely yes!",
    "Maybe! In Future",
    "Ask again later.",
    "Not looking good!",
    "The future looks bright!",
    "I don't think so!",
    "The stars say YES!"
]

def get_answer():
    return random.choice(answers)

while True:
    question = input("Ask your question (or type 'quit' to exit): ")

    if question.lower() == "quit":
        print("Goodbye,", name)
        break

    result = get_answer()
    print("Magic 8-Ball says:", result)