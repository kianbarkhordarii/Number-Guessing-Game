import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import json
import os

# Database file for scores
SCORE_FILE = "scores.json"

def load_scores():
    """Load high scores from JSON file."""
    if os.path.exists(SCORE_FILE):
        try:
            with open(SCORE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def save_scores(records):
    """Save high scores to JSON file."""
    with open(SCORE_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

class NumberGuessingGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Number Guessing Game 🎮")
        self.geometry("500x450")
        self.configure(bg="#f2f2f2") 

        # Game variables
        self.digit_count = tk.IntVar(value=3)
        self.target_number = None
        self.attempts = 0

        self.init_ui()
        self.start_new_game()

    def init_ui(self):
        """Setup the Graphical User Interface."""
        # Top Panel: Difficulty Selection
        top_panel = tk.Frame(self, bg="#e0e0e0", pady=10)
        top_panel.pack(pady=10, fill="x")
        
        tk.Label(top_panel, text="Digits:", bg="#e0e0e0", font=("Arial", 10, "bold")).pack(side="left", padx=10)
        
        options = [2, 3, 4, 5, 6]
        dropdown = tk.OptionMenu(top_panel, self.digit_count, *options, command=lambda _: self.start_new_game())
        dropdown.config(width=5)
        dropdown.pack(side="left")

        # Guess Input Field
        self.guess_entry = tk.Entry(self, font=("Arial", 24), justify="center", bd=2)
        self.guess_entry.pack(pady=20)
        self.guess_entry.bind("<Return>", lambda e: self.check_guess())

        # Check Button
        tk.Button(self, text="Check Guess", command=self.check_guess, bg="#4CAF50", fg="white", 
                  font=("Arial", 12, "bold"), padx=20, pady=5).pack()

        # Feedback Label
        self.feedback_label = tk.Label(self, text="Good Luck!", bg="#f2f2f2", font=("Arial", 12))
        self.feedback_label.pack(pady=15)

        # Leaderboard Listbox
        tk.Label(self, text="🏆 Top 10 High Scores", bg="#f2f2f2", font=("Arial", 10, "bold")).pack()
        self.leaderboard_list = tk.Listbox(self, width=55, height=8, font=("Courier", 10))
        self.leaderboard_list.pack(pady=5, padx=20)
        
        self.update_leaderboard()

    def start_new_game(self):
        """Reset game state and generate a new random number."""
        n = self.digit_count.get()
        self.target_number = random.randint(10**(n-1), (10**n)-1)
        self.attempts = 0
        self.feedback_label.config(text=f"Guess the {n}-digit number!", fg="black")
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus_set()

    def check_guess(self):
        """Validate input and check against the target number."""
        user_input = self.guess_entry.get().strip()
        
        if not user_input.isdigit() or len(user_input) != self.digit_count.get():
            messagebox.showwarning("Invalid Input", f"Please enter a {self.digit_count.get()}-digit number.")
            return

        guess = int(user_input)
        self.attempts += 1

        if guess == self.target_number:
            score = max(100 - (self.attempts - 1) * 10, 10)
            self.process_win(score)
        elif guess < self.target_number:
            self.feedback_label.config(text="⬆️ Higher!", fg="#2196F3")
        else:
            self.feedback_label.config(text="⬇️ Lower!", fg="#F44336")
        
        self.guess_entry.delete(0, tk.END)

    def process_win(self, score):
        """Handle win event and record the score."""
        messagebox.showinfo("You Won! 🎉", f"Correct! The number was {self.target_number}.\nScore: {score}")
        player_name = simpledialog.askstring("High Score", "Enter your name:")
        
        if player_name:
            records = load_scores()
            records.append({
                "name": player_name, 
                "score": score, 
                "digits": self.digit_count.get()
            })
            # Sort by score descending and keep top 10
            records = sorted(records, key=lambda x: x["score"], reverse=True)[:10]
            save_scores(records)
            self.update_leaderboard()
        
        self.start_new_game()

    def update_leaderboard(self):
        """Refresh the scores displayed in the app."""
        self.leaderboard_list.delete(0, tk.END)
        records = load_scores()
        for i, r in enumerate(records, 1):
            line = f"{i}. {r['name']:<15} | Score: {r['score']:<5} | Digits: {r['digits']}"
            self.leaderboard_list.insert(tk.END, line)

if __name__ == "__main__":
    game = NumberGuessingGame()
    game.mainloop()