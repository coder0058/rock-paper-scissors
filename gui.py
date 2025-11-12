import tkinter as tk

root = tk.Tk()
root.title("Rock-Paper-Scissors")
root.geometry("400x300")

welcome_label = tk.Label(root, text="Welcome to Rock-Paper-Scissors!", font=("Arial", 14))
welcome_label.pack(pady=20)

root.mainloop()
