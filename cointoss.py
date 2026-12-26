
import random

collection = {"h": 1, "t": 2}
collection1 = {1: "heads", 2: "tails"}

score = 0

print("🎮 WELCOME TO THE COIN TOSS CHALLENGE!")
print("You have 10 chances to guess correctly.")
print("Enter 'h' for Heads or 't' for Tails.")

for round in range(1, 11):

    print(f"\n---------- ROUND {round} ----------")

    user = input("Enter your call (h/t): ").lower()

    while user not in collection:
        print("Invalid choice! Please enter h or t.")
        user = input("Enter your call (h/t): ").lower()

    user_choice = collection[user]

    print(f"Your call: {collection1[user_choice]}")

    coin_toss = random.randint(1, 2)
    actual_toss = collection1[coin_toss]

    print(f"Coin toss result: {actual_toss}")

    if actual_toss == collection1[user_choice]:
        print("Your guess was CORRECT! 😎")
        score += 1
    else:
        print("Your guess was INCORRECT! 😫")
        score -= 1

    print(f"Your current score: {score}")

# Final results
print("\n========== GAME OVER ==========")
print(f"🏆 Your final score is: {score}")

if score == 10:
    print("LEGENDARY! PERFECT SCORE! 🔥")
elif score >= 5:
    print("Excellent performance! 🌟")
elif score > 0:
    print("Good job! Keep practicing! 👍")
elif score == 0:
    print("A balanced game! Try again! 😁")
else:
    print("Bad luck! Better luck next time! 🍀")
