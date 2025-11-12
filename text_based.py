import random

def get_user_choice():
    """Ask user for their move."""
    choices = ["rock", "paper", "scissors"]
    while True:
        choice = input("Choose (rock/paper/scissors) or 'q' to quit: ").strip().lower()
        if choice == 'q':
            return None
        if choice in choices:
            return choice
        print("❌ Invalid choice. Please try again.")

def main_game():
    """Basic version: only get moves from user and computer."""
    print("🎮 Welcome to Rock–Paper–Scissors!")

    while True:
        user_choice = get_user_choice()
        if user_choice is None:
            print("\n👋 You quit the game.")
            break

        computer_choice = random.choice(["rock", "paper", "scissors"])
        print(f"🪨 You chose {user_choice}, computer chose {computer_choice}.")

        play_again = input("Play another round? (y/n): ").strip().lower()
        if play_again != "y":
            print("\n👋 Thanks for playing!")
            break

if __name__ == "__main__":
    main_game()
