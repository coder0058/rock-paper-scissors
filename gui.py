import tkinter as tk
import random

# ----------------------
# Function to determine the winner
# ----------------------
def determine_winner(user, computer):
    if user == computer:
        return "Tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

# ----------------------
# GUI Setup
# ----------------------
root = tk.Tk()
root.title("Rock-Paper-Scissors")
root.geometry("400x450")

# Labels
welcome_label = tk.Label(root, text="Welcome to Rock-Paper-Scissors!", font=("Arial", 14))
welcome_label.pack(pady=10)

score_label = tk.Label(root, text="Player: 0 | Computer: 0", font=("Arial", 12))
score_label.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)

# ----------------------
# Score tracking
# ----------------------
player_score = 0
computer_score = 0

# ----------------------
# Function when player clicks a button
# ----------------------
def player_choice(choice):
    global player_score, computer_score
    computer_move = random.choice(["rock", "paper", "scissors"])
    result = determine_winner(choice, computer_move)

    if result == "You win!":
        player_score += 1
    elif result == "Computer wins!":
        computer_score += 1

    result_label.config(text=f"You chose {choice}, Computer chose {computer_move}.\n{result}")
    score_label.config(text=f"Player: {player_score} | Computer: {computer_score}")

# ----------------------
# Buttons for Rock, Paper, Scissors
# ----------------------
buttons_frame = tk.Frame(root)
buttons_frame.pack()

for move in ["rock", "paper", "scissors"]:
    btn = tk.Button(buttons_frame, text=move.capitalize(), width=10, command=lambda m=move: player_choice(m))
    btn.pack(side="left", padx=5)

# ----------------------
# Play Again and Quit Buttons
# ----------------------
def reset_game():
    global player_score, computer_score
    player_score = 0
    computer_score = 0
    score_label.config(text="Player: 0 | Computer: 0")
    result_label.config(text="")

def quit_game():
    root.destroy()

control_frame = tk.Frame(root)
control_frame.pack(pady=20)

play_again_button = tk.Button(control_frame, text="Play Again", width=10, command=reset_game)
play_again_button.pack(side="left", padx=5)

quit_button = tk.Button(control_frame, text="Quit", width=10, command=quit_game)
quit_button.pack(side="left", padx=5)

root.mainloop()
