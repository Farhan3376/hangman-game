"""
Display Module
Handles all UI display and user interaction
"""

from game.ascii_art import get_hangman_art


def clear_screen():
    """
    Print some newlines to give appearance of cleared screen.
    """
    print("\n" * 2)


def print_welcome():
    """
    Print welcome message.
    """
    print("=" * 60)
    print(" " * 20 + "HANGMAN GAME")
    print("=" * 60)
    print()


def print_category_selection(categories):
    """
    Print available categories for selection.
    
    Args:
        categories: List of category names
    """
    print("Available categories:")
    for i, category in enumerate(categories, 1):
        print(f"  {i}. {category}")
    print(f"  {len(categories) + 1}. All categories (random)")
    print()


def get_category_choice(categories):
    """
    Get category choice from user.
    
    Args:
        categories: List of available category names
        
    Returns:
        Selected category name or None for all categories
    """
    print_category_selection(categories)
    
    while True:
        choice = input("Choose a category (enter number or 'quit' to exit): ").strip()
        
        if choice.lower() == 'quit':
            return 'quit'
        
        try:
            choice_num = int(choice)
            if 1 <= choice_num <= len(categories):
                return categories[choice_num - 1]
            elif choice_num == len(categories) + 1:
                return None  # All categories
            else:
                print(f"Please enter a number between 1 and {len(categories) + 1}.")
        except ValueError:
            print("Please enter a valid number or 'quit'.")


def print_game_start(category, word_length):
    """
    Print game start message.
    
    Args:
        category: Selected category name
        word_length: Length of the word
    """
    clear_screen()
    print("=" * 60)
    print(f"New word selected from '{category}' (length {word_length})")
    print("=" * 60)
    print()


def print_game_state(game_state):
    """
    Print current game state including word progress, guessed letters, and attempts.
    
    Args:
        game_state: Current game state dictionary
    """
    from game.engine import get_word_progress
    
    # Word progress
    progress = get_word_progress(game_state['word'], game_state['correct_letters'])
    print(f"\nWord: {progress}")
    
    # Guessed letters
    if game_state['guessed_letters']:
        guessed_sorted = sorted(list(game_state['guessed_letters']))
        print(f"Guessed letters: {', '.join(guessed_sorted)}")
    else:
        print("Guessed letters: None")
    
    # Remaining attempts
    remaining = game_state['max_wrong_guesses'] - game_state['wrong_guesses']
    print(f"Remaining attempts: {remaining}")
    
    # ASCII art
    print(get_hangman_art(game_state['wrong_guesses']))


def get_user_input():
    """
    Get user input for their guess.
    
    Returns:
        Tuple of (input_type, value) where:
        - input_type is 'letter', 'full_word', or 'quit'
        - value is the actual input
    """
    print()
    user_input = input("Enter a letter (or type 'guess' to guess full word, 'quit' to exit): ").strip()
    
    if user_input.lower() == 'quit':
        return 'quit', None
    elif user_input.lower() == 'guess':
        full_word = input("Enter your full word guess: ").strip()
        return 'full_word', full_word
    else:
        return 'letter', user_input


def print_guess_result(result):
    """
    Print the result of a guess.
    
    Args:
        result: Dictionary containing guess result information
    """
    print()
    print(result['message'])


def print_game_over(game_state, score):
    """
    Print game over message with result and score.
    
    Args:
        game_state: Final game state
        score: Score earned this game
    """
    print("\n" + "=" * 60)
    
    if game_state['won']:
        print(f"🎉 YOU WIN! 🎉")
        print(f"The word was: {game_state['word']}")
        print(f"\nPoints earned this round: {score}")
    else:
        print(f"💀 GAME OVER 💀")
        print(f"The word was: {game_state['word']}")
        print(f"\nPoints earned this round: {score}")
    
    print("=" * 60)


def print_statistics(stats_display):
    """
    Print game statistics.
    
    Args:
        stats_display: Dictionary with formatted statistics
    """
    print("\n" + "-" * 60)
    print("GAME STATISTICS")
    print("-" * 60)
    print(f"Games played: {stats_display['games_played']}")
    print(f"Wins: {stats_display['wins']}")
    print(f"Losses: {stats_display['losses']}")
    print(f"Win rate: {stats_display['win_rate']:.2f}%")
    print(f"Total score: {stats_display['total_score']}")
    print(f"Average score per game: {stats_display['average_score']:.2f}")
    print("-" * 60)


def ask_play_again():
    """
    Ask user if they want to play again.
    
    Returns:
        Boolean indicating if user wants to play again
    """
    print()
    while True:
        choice = input("Play again? (yes/no): ").strip().lower()
        if choice in ['yes', 'y']:
            return True
        elif choice in ['no', 'n']:
            return False
        else:
            print("Please enter 'yes' or 'no'.")


def print_goodbye():
    """
    Print goodbye message.
    """
    print("\n" + "=" * 60)
    print(" " * 15 + "Thanks for playing!")
    print("=" * 60)