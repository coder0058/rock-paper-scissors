import tkinter as tk

def on_choice(choice):
    print(f"You chose: {choice}")

root = tk.Tk()
root.title("Rock-Paper-Scissors")
root.geometry("400x300")

welcome_label = tk.Label(root, text="Welcome to Rock-Paper-Scissors!", font=("Arial", 14))
welcome_label.pack(pady=20)

buttons_frame = tk.Frame(root)
buttons_frame.pack(pady=10)

for move in ["rock", "paper", "scissors"]:
    btn = tk.Button(buttons_frame, text=move.capitalize(), width=10, command=lambda m=move: on_choice(m))
    btn.pack(side="left", padx=5)

root.mainloop()
