import random

def get_user_choice():
    choices = ["rock", "paper", "scissors"]
    while True:
        choice = input("Choose (rock/paper/scissors) or 'q' to quit: ").strip().lower()
        if choice == 'q':
            return None
        if choice in choices:
            return choice
        print("❌ Invalid choice. Please try again.")

def decide_winner(user, computer):
    """Decide winner based on user and computer choices."""
    if user == computer:
        return "tie"
    wins = {"rock": "scissors", "scissors": "paper", "paper": "rock"}
    return "user" if wins[user] == computer else "computer"

def main_game():
    print("🎮 Welcome to Rock–Paper–Scissors!")

    while True:
        user_choice = get_user_choice()
        if user_choice is None:
            print("\n👋 You quit the game.")
            break

        computer_choice = random.choice(["rock", "paper", "scissors"])
        result = decide_winner(user_choice, computer_choice)

        if result == "user":
            print(f"✅ You chose {user_choice}, computer chose {computer_choice}. You win!")
        elif result == "computer":
            print(f"💻 You chose {user_choice}, computer chose {computer_choice}. Computer wins.")
        else:
            print(f"🤝 You both chose {user_choice}. It's a tie.")

        play_again = input("Play another round? (y/n): ").strip().lower()
        if play_again != "y":
            print("\n👋 Thanks for playing!")
            break

if __name__ == "__main__":
    main_game()
