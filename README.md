# Hangman Game

A terminal-based Hangman game written in Python with modular code structure, multiple categories, scoring system, and persistent statistics tracking.

## Features

- **Multiple Categories**: Animals, Countries, Programming, Science, or random selection from all words
- **Large Word List**: 1400+ words across all categories
- **Scoring System**: Earn points based on word length and performance
- **Statistics Tracking**: Track games played, wins, losses, win rate, and scores across sessions
- **Game Logging**: Detailed logs saved for each game in separate folders
- **ASCII Art**: Visual hangman drawing that updates with each wrong guess
- **Input Validation**: Handles invalid inputs gracefully
- **Full Word Guessing**: Option to guess the entire word at once

## Installation

No external dependencies required! Just Python 3.6 or higher.

1. Clone or download this repository
2. Navigate to the `hangman_game` folder
3. Run the game:

```bash
python main.py
```

## How to Play

1. **Start the Game**: Run `main.py`
2. **Choose a Category**: Select from Animals, Countries, Programming, Science, or All
3. **Guess Letters**: Enter single letters to guess
4. **Special Commands**:
   - Type `guess` to guess the full word
   - Type `quit` to exit the game
5. **Win Condition**: Reveal all letters before running out of attempts
6. **Lose Condition**: Make 6 wrong guesses

## Project Structure

```
hangman_game/
├── main.py                      # Entry point - game flow control
├── words/                       # Word lists
│   ├── words.txt               # All words (1400+)
│   └── categories/             # Category-specific word files
│       ├── animals.txt
│       ├── countries.txt
│       ├── programming.txt
│       └── science.txt
├── game/                        # Core game logic
│   ├── engine.py               # Game state and logic
│   ├── wordlist.py             # Word loading and selection
│   └── ascii_art.py            # Hangman drawings
├── ui/                          # User interface
│   └── display.py              # Display functions
├── game_log/                    # Auto-generated logs
│   ├── game1/
│   │   └── log.txt
│   ├── game2/
│   │   └── log.txt
│   └── statistics.json         # Persistent statistics
└── README.md                    # This file
```

## Wordlist Format

- **Location**: `words/words.txt` (master file) and `words/categories/*.txt` (category files)
- **Format**: One word per line, plain text
- **Requirements**: At least 1000 words total (currently 1400+)
- **Categories**: 
  - Animals: 280+ words
  - Countries: 280+ words  
  - Programming: 420+ words
  - Science: 430+ words

## Scoring Method

The scoring system rewards longer words and penalizes wrong guesses:

**Formula**: `score = (word_length × 10) - (wrong_guesses × 5)`

**Examples**:
- Word "python" (6 letters) with 2 wrong guesses: `(6 × 10) - (2 × 5) = 50 points`
- Word "cat" (3 letters) with 0 wrong guesses: `(3 × 10) - (0 × 5) = 30 points`
- Word "elephant" (8 letters) with 3 wrong guesses: `(8 × 10) - (3 × 5) = 65 points`

**Note**: Losing a game awards 0 points. Score cannot go below 0.

## Statistics Tracked

The game tracks the following statistics across all sessions:

- **Games Played**: Total number of games completed
- **Wins**: Number of games won
- **Losses**: Number of games lost
- **Win Rate**: Percentage of games won
- **Total Score**: Cumulative score across all games
- **Average Score**: Average score per game

Statistics are saved in `game_log/statistics.json` and persist between game sessions.

## Game Logs

Each game creates a new folder in `game_log/` (e.g., `game1/`, `game2/`, etc.) containing a detailed `log.txt` file with:

- Selected category and word
- Complete guess history with results
- Wrong guesses list and count
- Remaining attempts at end
- Final result (Win/Loss)
- Score earned
- Overall statistics after the game
- Timestamp
- Progress trace showing how the word was revealed

Logs are automatically numbered and never overwrite previous games.

## Code Organization

The code follows clean, modular programming principles:

- **main.py**: Entry point containing only high-level game flow
- **game/engine.py**: Core game logic (state management, guess processing, scoring, logging)
- **game/wordlist.py**: Word loading from files and random selection
- **game/ascii_art.py**: ASCII art hangman drawings (7 states: 0-6 wrong guesses)
- **ui/display.py**: All display and user interaction functions

All modules use **functions only** (no classes) and follow PEP 8 style guidelines where reasonable.

## ASCII Hangman States

The hangman drawing has 7 states (0-6 wrong guesses):

- **State 0**: Empty gallows
- **State 1**: Head
- **State 2**: Body
- **State 3**: Left arm
- **State 4**: Right arm
- **State 5**: Left leg
- **State 6**: Right leg (Game Over)

## Technical Details

- **Path Handling**: Uses `pathlib` for all file operations (cross-platform compatible)
- **Directory Creation**: Automatically creates required directories with `mkdir(parents=True, exist_ok=True)`
- **Input Validation**: Accepts only single alphabetic characters or special commands
- **Case Insensitive**: Treats 'A' and 'a' as the same letter
- **Persistent Storage**: Statistics saved as JSON, logs saved as text files

## Example Gameplay

```
============================================================
                    HANGMAN GAME
============================================================

Available categories:
  1. Animals
  2. Countries
  3. Programming
  4. Science
  5. All categories (random)

Choose a category (enter number or 'quit' to exit): 3

============================================================
New word selected from 'Programming' (length 6)
============================================================

Word: _ _ _ _ _ _
Guessed letters: None
Remaining attempts: 6

   +---+
   |   |
       |
       |
       |
       |
=========

Enter a letter (or type 'guess' to guess full word, 'quit' to exit): p

Correct! 'p' is in the word.

Word: p _ _ _ _ _
Guessed letters: p
Remaining attempts: 6
...

🎉 YOU WIN! 🎉
The word was: python

Points earned this round: 50

------------------------------------------------------------
GAME STATISTICS
------------------------------------------------------------
Games played: 1
Wins: 1
Losses: 0
Win rate: 100.00%
Total score: 50
Average score per game: 50.00
------------------------------------------------------------

Play again? (yes/no): 
```

## Contributing

Feel free to add more words to the category files or create new categories! Just ensure:
- One word per line
- Lowercase letters only
- No special characters
- Words match their category theme

## License

This is a student project created for educational purposes.

## Author

Created as part of a Python programming assignment focusing on modular code design, file I/O, and game development.
