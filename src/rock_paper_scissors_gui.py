"""
Filename: rock_paper_scissors_gui.py
Author: Andrias Zelele
Date: 2026-01-18
Description:
    A simple Rock-Paper-Scissors game built with Tkinter.

    The program begins with an intro screen where the user selects how many
    decisive rounds to play (ties are recorded but do not count as rounds).
    After the selected number of non-tie rounds, the game declares the overall
    winner and asks whether the user wants to play again.
"""

import random
import tkinter as tk
from tkinter import messagebox


class RockPaperScissorsApp:
    """
    A GUI-based Rock-Paper-Scissors application that manages:
    - Match setup through an intro screen
    - Round-based gameplay and score tracking
    - Tie handling (ties do not count toward round completion)
    - Match completion and replay workflow
    """

    # ============================================================
    # Constructor / Initialization
    # ============================================================

    """
    Initializes the application window, state variables, and UI screens.

    Responsibilities:
    - Creates and configures the root Tkinter window
    - Initializes game rules, match settings, and scoring variables
    - Creates Tkinter StringVars for UI updates
    - Builds intro and game screens
    - Displays the intro screen as the starting view
    """
    def __init__(self) -> None:
        self.scissors_btn = None
        self.paper_btn = None
        self.rock_btn = None
        self.round_entry = None

        self.root = tk.Tk()
        self.root.title("Rock Paper Scissors")
        self.root.geometry(self.center_window())
        self.root.resizable(False, False)

        self.choices = ["Rock", "Paper", "Scissors"]
        self.wins_against = {
            "Rock": "Scissors",
            "Paper": "Rock",
            "Scissors": "Paper"
        }

        self.total_rounds = 0
        self.rounds_played = 0

        self.user_wins = 0
        self.comp_wins = 0
        self.ties = 0

        self.user_choice_var = tk.StringVar(value="Your choice: —")
        self.comp_choice_var = tk.StringVar(value="Computer choice: —")
        self.result_var = tk.StringVar(value="Welcome! Choose rounds to start.")
        self.score_var = tk.StringVar(value=self.score_text())
        self.round_var = tk.StringVar(value="Round: — / —")

        self.intro_frame = tk.Frame(self.root)
        self.game_frame = tk.Frame(self.root)

        self.build_intro_ui()
        self.build_game_ui()
        self.show_intro()

    # ============================================================
    # Window Helpers
    # ============================================================

    """
    Centers the application window on the user's screen.

    Responsibilities:
    - Reads the user's screen dimensions
    - Computes x/y coordinates to center the window
    - Returns a geometry string usable by Tkinter (e.g., "560x380+100+50")

    @return str: Tkinter geometry string for a centered window
    """
    def center_window(self) -> str:
        window_height = 380
        window_width = 560

        self.root.update_idletasks()

        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        x_coordinate = int((screen_width / 2) - (window_width / 2))
        y_coordinate = int((screen_height / 2) - (window_height / 2))

        return f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}"

    # ============================================================
    # Intro Screen
    # ============================================================

    """
    Builds the intro screen UI where the user selects the number of rounds.

    Responsibilities:
    - Displays a welcome title and round-selection prompt
    - Creates an Entry field for number of rounds
    - Provides buttons to start, show rules, or quit

    Notes:
    - This method is called once during initialization.
    - The created widgets are reused whenever the intro screen is shown.
    """
    def build_intro_ui(self) -> None:
        title = tk.Label(
            self.intro_frame,
            text="Welcome to Rock Paper Scissors!",
            font=("Arial", 18, "bold"),
        )
        title.pack(pady=(22, 10))

        subtitle = tk.Label(
            self.intro_frame,
            text="How many rounds are we playing?",
            font=("Arial", 12),
        )
        subtitle.pack(pady=(0, 10))

        entry_wrap = tk.Frame(self.intro_frame)
        entry_wrap.pack(pady=(0, 10))

        tk.Label(entry_wrap, text="Rounds:", font=("Arial", 12)).grid(row=0, column=0, padx=8)

        self.round_entry = tk.Entry(entry_wrap, width=10, font=("Arial", 12), justify="center")
        self.round_entry.grid(row=0, column=1, padx=8)
        self.round_entry.insert(0, "1-50")

        hint = tk.Label(
            self.intro_frame,
            text="Tip: Pick 1–50 rounds (ex: 3, 5, 7).",
            font=("Arial", 10),
        )
        hint.pack(pady=(0, 14))

        btns = tk.Frame(self.intro_frame)
        btns.pack(pady=(4, 0))

        tk.Button(btns, text="Start Game", width=14, command=self.start_match).grid(row=0, column=0, padx=10)
        tk.Button(btns, text="Rules", width=10, command=self.show_rules).grid(row=0, column=1, padx=10)
        tk.Button(btns, text="Quit", width=10, command=self.root.destroy).grid(row=0, column=2, padx=10)

    """
    Displays the intro screen and prepares the round input field.

    Responsibilities:
    - Hides the game screen frame
    - Shows the intro screen frame
    - Focuses and highlights the rounds Entry widget for quick input
    """
    def show_intro(self) -> None:
        self.game_frame.pack_forget()
        self.intro_frame.pack(fill="both", expand=True)

        self.round_entry.focus_set()
        self.round_entry.selection_range(0, tk.END)

    """
    Starts a new match based on the rounds entered by the user.

    Responsibilities:
    - Validates the rounds input (must be an integer within 1–50)
    - Stores the match round limit
    - Resets match state and score counters
    - Transitions the UI from intro screen to game screen
    """
    def start_match(self) -> None:
        raw = self.round_entry.get().strip()

        if not raw.isdigit():
            messagebox.showerror("Invalid Rounds", "Please enter a whole number (example: 3).")
            return

        rounds = int(raw)

        if rounds < 1 or rounds > 50:
            messagebox.showerror("Invalid Rounds", "Please choose a number between 1 and 50.")
            return

        self.total_rounds = rounds
        self.reset_score(match_reset=True)
        self.show_game()

    # ============================================================
    # Game Screen
    # ============================================================

    """
    Builds and initializes the main gameplay user interface.

    Responsibilities:
    - Creates and lays out labels for round progress, choices, and results
    - Creates Rock/Paper/Scissors buttons for user input
    - Displays score tracking information
    - Provides controls for resetting the match, viewing rules, and quitting

    Notes:
    - This method is called once during initialization.
    - Widgets created here are reused throughout the game session.
    """
    def build_game_ui(self) -> None:
        title = tk.Label(self.game_frame, text="Rock  Paper  Scissors", font=("Arial", 18, "bold"))
        title.pack(pady=(14, 6))

        round_label = tk.Label(self.game_frame, textvariable=self.round_var, font=("Arial", 12, "bold"))
        round_label.pack(pady=(0, 10))

        info_frame = tk.Frame(self.game_frame)
        info_frame.pack(pady=(0, 10))

        tk.Label(info_frame, textvariable=self.user_choice_var, font=("Arial", 12)).grid(row=0, column=0, padx=12)
        tk.Label(info_frame, textvariable=self.comp_choice_var, font=("Arial", 12)).grid(row=0, column=1, padx=12)

        result_label = tk.Label(self.game_frame, textvariable=self.result_var, font=("Arial", 14))
        result_label.pack(padx=18, pady=(6, 10))

        btn_frame = tk.Frame(self.game_frame)
        btn_frame.pack(pady=(8, 10))

        self.rock_btn = tk.Button(btn_frame, text="Rock", width=12, command=lambda: self.play_round("Rock"))
        self.paper_btn = tk.Button(btn_frame, text="Paper", width=12, command=lambda: self.play_round("Paper"))
        self.scissors_btn = tk.Button(btn_frame, text="Scissors", width=12, command=lambda: self.play_round("Scissors"))

        self.rock_btn.grid(row=0, column=0, padx=8)
        self.paper_btn.grid(row=0, column=1, padx=8)
        self.scissors_btn.grid(row=0, column=2, padx=8)

        score_label = tk.Label(self.game_frame, textvariable=self.score_var, font=("Arial", 12, "bold"))
        score_label.pack(pady=(8, 8))

        bottom = tk.Frame(self.game_frame)
        bottom.pack(pady=(6, 0))

        tk.Button(bottom, text="Reset Match", width=14, command=self.confirm_reset_match).grid(row=0, column=0, padx=8)
        tk.Button(bottom, text="Rules", width=10, command=self.show_rules).grid(row=0, column=1, padx=8)
        tk.Button(bottom, text="Quit", width=10, command=self.root.destroy).grid(row=0, column=2, padx=8)

    """
    Displays the main game screen and initializes round UI text.

    Responsibilities:
    - Hides the intro frame
    - Shows the game frame
    - Updates the round label to reflect current match settings
    - Sets the initial gameplay prompt message
    """
    def show_game(self) -> None:
        self.intro_frame.pack_forget()
        self.game_frame.pack(fill="both", expand=True)

        self.update_round_text()
        self.result_var.set("Click Rock, Paper, or Scissors to play!")

    # ============================================================
    # Game Logic
    # ============================================================

    """
    Plays a single round of Rock-Paper-Scissors.

    Responsibilities:
    - Prevents gameplay if match is already complete
    - Randomly selects the computer's move
    - Updates choice labels and round result message
    - Updates score counters
    - Increments the round counter only for non-tie rounds
    - Ends the match when the required number of decisive rounds is reached

    @param user_choice (str): The user's selected move ("Rock", "Paper", or "Scissors")
    """
    def play_round(self, user_choice: str) -> None:
        if self.rounds_played >= self.total_rounds:
            return

        comp_choice = random.choice(self.choices)

        self.user_choice_var.set(f"Your choice: {user_choice}")
        self.comp_choice_var.set(f"Computer choice: {comp_choice}")

        result = self.determine_winner(user_choice, comp_choice)
        self.result_var.set(result)

        if user_choice != comp_choice:
            self.rounds_played += 1
            self.update_round_text()

        self.score_var.set(self.score_text())

        if self.rounds_played >= self.total_rounds:
            self.end_match()

    """
    Determines the winner of a single round and updates score counters.

    Responsibilities:
    - Detects tie conditions and increments tie counter
    - Determines whether the user or computer won based on game rules
    - Updates the appropriate win counter
    - Returns a user-friendly message describing the round outcome

    @param user (str): The user's move
    @param comp (str): The computer's move
    @return str: A message describing the round outcome
    """
    def determine_winner(self, user: str, comp: str) -> str:
        if user == comp:
            self.ties += 1
            return "Round result: Tie"

        if self.wins_against[user] == comp:
            self.user_wins += 1
            return "Round result: You win"
        else:
            self.comp_wins += 1
            return "Round result: Computer wins"

    """
    Ends the current match, displays results, and prompts for replay.

    Responsibilities:
    - Disables gameplay buttons to prevent further input
    - Determines the overall match winner from score totals
    - Shows a match summary in a dialog box
    - Asks the user whether they want to play again
    - Resets and returns to intro if replaying, otherwise exits the program
    """
    def end_match(self) -> None:
        self.set_choice_buttons_enabled(False)

        if self.user_wins > self.comp_wins:
            overall = "YOU won the match!"
        elif self.comp_wins > self.user_wins:
            overall = "Computer won the match!"
        else:
            overall = "The match is a TIE!"

        messagebox.showinfo(
            "Match Over",
            f"Match finished!\n\n"
            f"Rounds: {self.total_rounds}\n"
            f"You: {self.user_wins}\n"
            f"Computer: {self.comp_wins}\n"
            f"Ties: {self.ties}\n\n"
            f"Winner: {overall}"
        )

        play_again = messagebox.askyesno("Play Again?", "Do you want to play again?")
        if play_again:
            self.reset_score(match_reset=True)
            self.show_intro()
        else:
            self.root.destroy()

    # ============================================================
    # Helper Methods / Actions
    # ============================================================

    """
    Updates the displayed round progress for the current match.

    Responsibilities:
    - Computes the next round label value from rounds played and total rounds
    - Updates the round StringVar so the UI refreshes automatically
    """
    def update_round_text(self) -> None:
        current = min(self.rounds_played + 1, self.total_rounds) if self.total_rounds > 0 else 0
        self.round_var.set(f"Round: {current} / {self.total_rounds}")

    """
    Enables or disables the Rock, Paper, and Scissors buttons.

    Responsibilities:
    - Applies a Tkinter NORMAL/DISABLED state to all choice buttons

    @param enabled (bool): True to enable buttons, False to disable them
    """
    def set_choice_buttons_enabled(self, enabled: bool) -> None:
        state = tk.NORMAL if enabled else tk.DISABLED
        self.rock_btn.config(state=state)
        self.paper_btn.config(state=state)
        self.scissors_btn.config(state=state)

    """
    Creates the formatted score string used by the score display label.

    Responsibilities:
    - Builds a single consistent score string from current counters

    @return str: The formatted score string
    """
    def score_text(self) -> str:
        return f"Score You: {self.user_wins}   Computer: {self.comp_wins}   Ties: {self.ties}"

    """
    Resets score counters and optionally resets match progress.

    Responsibilities:
    - Resets wins and tie counters to zero
    - If match_reset is True, resets decisive rounds played to zero
    - Resets displayed UI text and re-enables choice buttons

    @param match_reset (bool): True to reset match progress, False to keep it
    """
    def reset_score(self, match_reset: bool = False) -> None:
        self.user_wins = 0
        self.comp_wins = 0
        self.ties = 0

        if match_reset:
            self.rounds_played = 0

        self.user_choice_var.set("Your choice: —")
        self.comp_choice_var.set("Computer choice: —")
        self.result_var.set("Ready to play!")
        self.score_var.set(self.score_text())
        self.update_round_text()
        self.set_choice_buttons_enabled(True)

    """
    Confirms with the user before resetting the current match.

    Responsibilities:
    - Prompts the user with a confirmation dialog
    - If confirmed, resets match state and returns to the intro screen
    """
    def confirm_reset_match(self) -> None:
        ok = messagebox.askyesno("Reset Match", "Reset this match and choose rounds again?")
        if ok:
            self.reset_score(match_reset=True)
            self.show_intro()

    """
    Displays the game rules in a popup dialog.

    Responsibilities:
    - Explains the win conditions for each move
    - States that ties do not count toward the selected round total
    """
    def show_rules(self) -> None:
        messagebox.showinfo(
            "Rules",
            "Rock beats Scissors\n"
            "Scissors beats Paper\n"
            "Paper beats Rock\n\n"
            "Ties do not count toward the round total."
        )

    """
    Starts the Tkinter event loop to run the GUI application.

    Responsibilities:
    - Transfers control to Tkinter to handle events, rendering, and callbacks
    """
    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    app = RockPaperScissorsApp()
    app.run()
