import art
from game_data import data
import random

def display_art(person_1, person_2, current_score):
    """Shows the first two candidates with details and indicates in the right spot that you guessed right."""
    print(art.logo)
    if current_score > 0:
        print(f"You're right! Current score: {current_score}.")
    print(f"Compare A: {person_1['name']}, a {person_1['description']}, from {person_1['country']}.")
    print(art.vs)
    print(f"Against: {person_2['name']}, a {person_2['description']}, from {person_2['country']}.")

play_again = True
while play_again:
    score = 0
    compare_a = random.choice(data)
    compare_b = random.choice(data)
    while compare_a["follower_count"] == compare_b["follower_count"]:
        compare_a = random.choice(data)

    game_over = False
    while not game_over:
        display_art(person_1=compare_a, person_2=compare_b, current_score=score)
        answer = input("Who has more followers? Type 'A' or 'B': ").lower().strip()
        while answer != "a" and answer != "b":
            answer = input("Please enter 'A' or 'B': ").lower().strip()
        if (answer == "a" and compare_a["follower_count"] > compare_b["follower_count"] or
                answer == "b" and compare_b["follower_count"] > compare_a["follower_count"]):
            print("\n" * 20)
            score += 1
            compare_a = compare_b
            compare_b = random.choice(data)
            while compare_a["follower_count"] == compare_b["follower_count"]:
                compare_b = random.choice(data)
        else:
            print("\n"*20)
            print(art.logo)
            answer_play_again = input(f"Sorry, that's wrong. Final score: {score}\nDo you want to play again? Type 'Y' or 'N': ").lower().strip()
            while answer_play_again != "y" and answer_play_again != "n":
                answer_play_again = input("Please enter 'Y' or 'N': ").lower().strip()
            if answer_play_again == "n":
                play_again = False
            else:
                print("\n"*20)
            break