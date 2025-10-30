"""
Game Engine Module
Core gameplay logic and state management
"""

import json
from pathlib import Path
from datetime import datetime


def initialize_game_state(word, category):
    """
    Initialize a new game state.
    
    Args:
        word: The secret word to guess
        category: The category of the word
        
    Returns:
        Dictionary containing the game state
    """
    return {
        'word': word.lower(),
        'category': category,
        'guessed_letters': set(),
        'correct_letters': set(),
        'wrong_guesses': 0,
        'max_wrong_guesses': 6,
        'game_over': False,
        'won': False,
        'guess_history': []  # List of tuples: (letter, correct/wrong)
    }


def get_word_progress(word, correct_letters):
    """
    Get the current progress of the word with underscores for unknown letters.
    
    Args:
        word: The secret word
        correct_letters: Set of correctly guessed letters
        
    Returns:
        String showing word progress (e.g., "p _ t h _ n")
    """
    progress = []
    for letter in word:
        if letter in correct_letters:
            progress.append(letter)
        else:
            progress.append('_')
    
    return ' '.join(progress)


def is_valid_letter_guess(guess):
    """
    Check if a guess is a valid single letter.
    
    Args:
        guess: The user's input
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not guess:
        return False, "Please enter a letter."
    
    if len(guess) != 1:
        return False, "Please enter only one letter at a time."
    
    if not guess.isalpha():
        return False, "Please enter a letter (A-Z only)."
    
    return True, ""


def process_letter_guess(game_state, letter):
    """
    Process a letter guess and update game state.
    
    Args:
        game_state: Current game state dictionary
        letter: The guessed letter (will be lowercased)
        
    Returns:
        Dictionary with keys: 'already_guessed', 'correct', 'message'
    """
    letter = letter.lower()
    
    # Check if letter was already guessed
    if letter in game_state['guessed_letters']:
        return {
            'already_guessed': True,
            'correct': letter in game_state['word'],
            'message': f"You already guessed '{letter}'!"
        }
    
    # Add to guessed letters
    game_state['guessed_letters'].add(letter)
    
    # Check if letter is in the word
    if letter in game_state['word']:
        game_state['correct_letters'].add(letter)
        game_state['guess_history'].append((letter, True))
        return {
            'already_guessed': False,
            'correct': True,
            'message': f"Correct! '{letter}' is in the word."
        }
    else:
        game_state['wrong_guesses'] += 1
        game_state['guess_history'].append((letter, False))
        return {
            'already_guessed': False,
            'correct': False,
            'message': f"Wrong! '{letter}' is not in the word."
        }


def process_full_word_guess(game_state, guess_word):
    """
    Process a full word guess.
    
    Args:
        game_state: Current game state dictionary
        guess_word: The full word guess
        
    Returns:
        Dictionary with keys: 'correct', 'message'
    """
    guess_word = guess_word.lower()
    
    if guess_word == game_state['word']:
        # Correct full word guess - reveal all letters
        game_state['correct_letters'] = set(game_state['word'])
        game_state['guess_history'].append((f"FULL_WORD:{guess_word}", True))
        return {
            'correct': True,
            'message': f"Correct! The word is '{game_state['word']}'!"
        }
    else:
        # Wrong full word guess
        game_state['wrong_guesses'] += 1
        game_state['guess_history'].append((f"FULL_WORD:{guess_word}", False))
        return {
            'correct': False,
            'message': f"Wrong! '{guess_word}' is not the word."
        }


def check_game_over(game_state):
    """
    Check if the game is over (win or lose) and update game state.
    
    Args:
        game_state: Current game state dictionary
        
    Returns:
        None (updates game_state in place)
    """
    # Check win condition
    if set(game_state['word']) == game_state['correct_letters']:
        game_state['game_over'] = True
        game_state['won'] = True
    
    # Check lose condition
    elif game_state['wrong_guesses'] >= game_state['max_wrong_guesses']:
        game_state['game_over'] = True
        game_state['won'] = False


def calculate_score(word_length, wrong_guesses):
    """
    Calculate score for a won game.
    Formula: word_length * 10 - wrong_guesses * 5
    
    Args:
        word_length: Length of the word
        wrong_guesses: Number of wrong guesses
        
    Returns:
        Integer score (minimum 0)
    """
    score = (word_length * 10) - (wrong_guesses * 5)
    return max(0, score)  # Ensure score doesn't go negative


def load_statistics():
    """
    Load game statistics from file.
    Returns:
        Dictionary with statistics or default values if file doesn't exist
    """
    stats_file = Path(__file__).parent.parent / 'game_log' / 'statistics.json'
    
    default_stats = {
        'games_played': 0,
        'wins': 0,
        'losses': 0,
        'total_score': 0
    }

    if stats_file.exists():
        try:
            with open(stats_file, 'r', encoding='utf-8') as f:
                stats = json.load(f)
            
            # Ensure all required keys exist (fill missing with defaults)
            for key, value in default_stats.items():
                if key not in stats:
                    stats[key] = value
            
            return stats
        except (json.JSONDecodeError, OSError):
            # If file corrupted, reset stats
            return default_stats

    return default_stats



def save_statistics(stats):
    """
    Save game statistics to file.
    
    Args:
        stats: Dictionary containing statistics
    """
    stats_file = Path(__file__).parent.parent / 'game_log' / 'statistics.json'
    stats_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(stats_file, 'w', encoding='utf-8') as f:
        json.dump(stats, f, indent=2)


def update_statistics(stats, won, score):
    """
    Update statistics after a game.
    
    Args:
        stats: Current statistics dictionary
        won: Boolean indicating if player won
        score: Score earned this game
        
    Returns:
        Updated statistics dictionary
    """
    stats['games_played'] += 1
    
    if won:
        stats['wins'] += 1
        stats['total_score'] += score
    else:
        stats['losses'] += 1
    
    return stats


def get_statistics_display(stats):
    """
    Get formatted statistics for display.
    
    Args:
        stats: Statistics dictionary
        
    Returns:
        Dictionary with formatted statistics
    """
    games_played = stats['games_played']
    wins = stats['wins']
    
    if games_played > 0:
        win_rate = (wins / games_played) * 100
        avg_score = stats['total_score'] / games_played
    else:
        win_rate = 0.0
        avg_score = 0.0
    
    return {
        'games_played': games_played,
        'wins': wins,
        'losses': stats['losses'],
        'total_score': stats['total_score'],
        'win_rate': win_rate,
        'average_score': avg_score
    }


def get_next_game_number():
    """
    Get the next game number for logging.
    
    Returns:
        Integer game number
    """
    game_log_dir = Path(__file__).parent.parent / 'game_log'
    game_log_dir.mkdir(parents=True, exist_ok=True)
    
    # Find existing game folders
    existing_games = []
    for folder in game_log_dir.iterdir():
        if folder.is_dir() and folder.name.startswith('game'):
            try:
                game_num = int(folder.name.replace('game', ''))
                existing_games.append(game_num)
            except ValueError:
                continue
    
    if existing_games:
        return max(existing_games) + 1
    else:
        return 1


def create_game_log(game_state, stats, score):
    """
    Create a log file for the completed game.
    
    Args:
        game_state: The final game state
        stats: Current statistics
        score: Score earned this game
    """
    game_num = get_next_game_number()
    game_folder = Path(__file__).parent.parent / 'game_log' / f'game{game_num}'
    game_folder.mkdir(parents=True, exist_ok=True)
    
    log_file = game_folder / 'log.txt'
    
    # Build log content
    log_lines = []
    log_lines.append(f"Game {game_num} Log")
    log_lines.append("=" * 50)
    log_lines.append(f"Category: {game_state['category']}")
    log_lines.append(f"Word: {game_state['word']}")
    log_lines.append(f"Word Length: {len(game_state['word'])}")
    log_lines.append("")
    
    # Guess history
    log_lines.append("Guesses (in order):")
    for i, (guess, correct) in enumerate(game_state['guess_history'], 1):
        result = "Correct" if correct else "Wrong"
        log_lines.append(f"{i}. {guess} → {result}")
    log_lines.append("")
    
    # Wrong guesses list
    wrong_letters = [g for g, c in game_state['guess_history'] 
                     if not c and not g.startswith('FULL_WORD:')]
    log_lines.append(f"Wrong Guesses List: {', '.join(wrong_letters) if wrong_letters else 'None'}")
    log_lines.append(f"Wrong Guesses Count: {game_state['wrong_guesses']}")
    log_lines.append(f"Remaining Attempts at End: {game_state['max_wrong_guesses'] - game_state['wrong_guesses']}")
    log_lines.append("")
    
    # Result
    result = "Win" if game_state['won'] else "Loss"
    log_lines.append(f"Result: {result}")
    log_lines.append(f"Points Earned: {score}")
    log_lines.append(f"Total Score (after this round): {stats['total_score']}")
    log_lines.append("")
    
    # Statistics
    stats_display = get_statistics_display(stats)
    log_lines.append(f"Games Played: {stats_display['games_played']}")
    log_lines.append(f"Wins: {stats_display['wins']}")
    log_lines.append(f"Losses: {stats_display['losses']}")
    log_lines.append(f"Win Rate: {stats_display['win_rate']:.2f}%")
    log_lines.append("")
    
    # Timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_lines.append(f"Date & Time: {timestamp}")
    log_lines.append("=" * 50)
    log_lines.append("")
    
    # Session notes
    log_lines.append("Session Notes:")
    log_lines.append(f"- ASCII hangman reached state {game_state['wrong_guesses']} after {game_state['wrong_guesses']} wrong guess(es).")
    
    # Progress trace
    log_lines.append("- Progress trace:")
    progress_states = []
    correct_so_far = set()
    
    # Initial state
    progress_states.append("  " + get_word_progress(game_state['word'], correct_so_far))
    
    # Each guess
    for guess, correct in game_state['guess_history']:
        if guess.startswith('FULL_WORD:'):
            if correct:
                progress_states.append(f"  {game_state['word']} (full word guess correct)")
        else:
            if correct:
                correct_so_far.add(guess)
                progress_states.append(f"  {get_word_progress(game_state['word'], correct_so_far)}")
            else:
                progress_states.append(f"  {get_word_progress(game_state['word'], correct_so_far)} ({guess} wrong — no progress change)")
    
    log_lines.extend(progress_states)
    log_lines.append("=" * 50)
    
    # Write to file
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(log_lines))
