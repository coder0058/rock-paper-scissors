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

def decide_winner(user, computer):
    """Decide winner based on user and computer choices."""
    if user == computer:
        return "tie"
    wins = {"rock": "scissors", "scissors": "paper", "paper": "rock"}
    return "user" if wins[user] == computer else "computer"

def play_round():
    """Play one round of the game."""
    user_choice = get_user_choice()
    if user_choice is None:
        return None

    computer_choice = random.choice(["rock", "paper", "scissors"])
    result = decide_winner(user_choice, computer_choice)

    if result == "user":
        print(f"✅ You chose {user_choice}, computer chose {computer_choice}. You win!")
        return "user"
    elif result == "computer":
        print(f"💻 You chose {user_choice}, computer chose {computer_choice}. Computer wins.")
        return "computer"
    else:
        print(f"🤝 You both chose {user_choice}. It's a tie.")
        return "tie"

def main_game():
    """Main game loop for one session."""
    print("🎮 Welcome to Rock–Paper–Scissors!")
    score = {"user": 0, "computer": 0, "tie": 0}

    while True:
        result = play_round()
        if result is None:
            print("\n👋 You quit the game.")
            break
        score[result] += 1

        print(f"🏆 Score → You: {score['user']} | Computer: {score['computer']} | Ties: {score['tie']}\n")

        play_again = input("Play another round? (y/n): ").strip().lower()
        if play_again != "y":
            print("\n👋 Ending this session. Final scores:")
            break

    print(f"🏁 Session Score → You: {score['user']} | Computer: {score['computer']} | Ties: {score['tie']}")

def main():
    """Outer loop to allow restarting the game after quitting."""
    while True:
        main_game()
        restart = input("\nDo you want to start a new game? (y/n): ").strip().lower()
        if restart != "y":
            print("\n👋 Thanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()
