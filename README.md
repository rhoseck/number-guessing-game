# Number Guessing Game (CLI)

Simple command-line number guessing game. The computer picks a random number between 1 and 100, and you try to guess it within a limited number of attempts based on the difficulty you choose.

Features
- Difficulty selection: Easy (10), Medium (5), Hard (3)
- Higher/Less feedback for each guess
- Play multiple rounds
- Timer per round
- Hints after a few wrong guesses
- High-score persistence per difficulty (stored in `high_scores.json`)

How to run
1. Ensure you have Python 3.6+ installed.
2. From the project directory run:

```bash
python "number_guessing_game.py"
```

Notes
- A high score file `high_scores.json` will be created in the same folder to store best attempts/time per difficulty.
- The game validates input and will prompt again for invalid values.

Enjoy and good luck!
