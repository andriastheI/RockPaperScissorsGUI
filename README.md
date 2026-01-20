# Rock Paper Scissors — Python GUI Game

A fully-featured **GUI-based Rock Paper Scissors game** written in **Python 3.12** using **Tkinter**.  
This project demonstrates event-driven programming, clean UI design, strong input validation, and professional coding practices.

---

## Features

- Interactive **Tkinter GUI**
- Custom match length selection (**1–50 decisive rounds**)
- Button-based gameplay (Rock, Paper, Scissors)
- Real-time scoreboard
- Tie tracking (ties do **not** count toward round completion)
- Automatic winner detection after all decisive rounds
- Replay support with round re-selection
- Clean and well-documented source code

---

## Requirements

- **Python 3.12**
- Tkinter (included with standard Python installations)

Check your Python version:

```bash
python --version
```

or

```bash
python3 --version
```

---

## How to Run

1. **Clone the repository**

```bash
git clone https://github.com/andriastheI/RockPaperScissorsGUI.git
```

2. **Navigate into the project**

```bash
cd RockPaperScissorsGUI
```

3. **Run the game**

```bash
python src/rock_paper_scissors_gui.py
```

or

```bash
python3 src/rock_paper_scissors_gui.py
```

---

## How to Play

1. Launch the application.
2. On the welcome screen, enter how many rounds you want to play (**1–50**).
3. Click **Start Game** to begin.
4. Each round, click:
   - **Rock**
   - **Paper**
   - **Scissors**
5. The computer selects randomly.
6. The scoreboard updates after every round.
7. Ties are tracked but **do not count** toward completing the match.
8. After all decisive rounds are played, the overall winner is displayed.
9. Choose whether you want to play again or exit the application.

---

## Design Notes

- Uses **event-driven programming** with Tkinter callbacks.
- Match length is enforced to guarantee a final winner.
- All user input is validated to prevent runtime errors.
- UI components are created once and reused efficiently.
- Code follows clean formatting and documentation standards.

---

## Project Structure

```text
RockPaperScissorsGUI/
│
├── src/
│   └── rock_paper_scissors_gui.py
│
├── README.md
└── .gitignore
```

---

## Author

**Andrias Zelele**  
Computer Science Student  
Python 3.12 • Tkinter

---

## Purpose

This project was created for educational purposes.
