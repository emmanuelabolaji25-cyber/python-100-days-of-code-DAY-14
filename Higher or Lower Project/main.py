import random
from art import logo, vs
from game_data import data


def get_random_account():
    """Selects and returns a random profile from the game dataset."""
    return random.choice(data)


def format_data(account):
    """Formats the account data into a scannable, descriptive string."""
    name = account["name"]
    description = account["description"]
    country = account["country"]
    return f"{name}, a {description}, from {country}"


def check_answer(guess, a_followers, b_followers):
    """Checks user's guess input against real follower integer metrics."""
    if a_followers > b_followers:
        return guess == "a"
    else:
        return guess == "b"


def play_game():
    print(logo)
    score = 0
    game_should_continue = True

    # Initialize the baseline contestant (Slot A)
    account_a = get_random_account()

    while game_should_continue:
        # Pick a fresh challenger (Slot B)
        account_b = get_random_account()

        # Keep picking if Slot A and Slot B happen to be identical
        while account_a == account_b:
            account_b = get_random_account()

        print(f"Compare A: {format_data(account_a)}.")
        print(vs)
        print(f"Against B: {format_data(account_b)}.")

        # Clean user input by removing extra spaces and forcing lowercase
        guess = input("Who has more followers? Type 'A' or 'B': ").strip().lower()

        a_followers = account_a["follower_count"]
        b_followers = account_b["follower_count"]

        # Evaluate user selection
        is_correct = check_answer(guess, a_followers, b_followers)

        # Clear old text out of view to match the demo screen behavior
        print("\n" * 20)
        print(logo)

        if is_correct:
            score += 1
            print(f"You're right! Current score: {score}.")
            # The challenger wins and becomes the next round's baseline
            account_a = account_b
        else:
            game_should_continue = False
            print(f"Sorry, that's wrong. Final score: {score}")


# Start the game system execution
if __name__ == "__main__":
    play_game()
