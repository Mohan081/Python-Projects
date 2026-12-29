"""Higher or Lower follower-count game."""

import os
import random

import resource


# Start with a random account for option A.
choice_a = random.choice(resource.data)

# Keep track of the player's score and the current round choices.
score = 0
user_choice = ""
high = ""

# Continue playing while the player's answer matches the higher account.
while user_choice == high:
    print(resource.logo)
    print(f"Your score: {score}")
    print(
        f"Compare A: {choice_a['name']}, "
        f"{choice_a['description']}, {choice_a['country']}"
    )
    print(resource.vs)

    # Choose a different account for option B.
    choice_b = random.choice(resource.data)
    print(
        f"Against B: {choice_b['name']}, "
        f"{choice_b['description']}, {choice_b['country']}"
    )

    # Convert follower counts to integers before comparing them.
    followers_a = int(choice_a["follower_count"])
    followers_b = int(choice_b["follower_count"])

    # A tie is treated as A being the higher choice.
    if followers_a >= followers_b:
        high = "A"
    else:
        high = "B"

    user_choice = input(
        "Who has more followers? Type 'A' or 'B': "
    ).upper()

    if user_choice == high:
        score += 1
        choice_a = choice_b
        os.system("cls")
    else:
        print(f"You Lost.\nFinal Score: {score}")