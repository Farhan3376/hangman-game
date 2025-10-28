"""
Hangman Game - Main Entry Point
Terminal-based word guessing game with categories, scoring, and statistics
"""

from game.wordlist import get_available_categories, select_random_word
from game.engine import (
    initialize_game_state,
    is_valid_letter_guess,
    process_letter_guess,
    process_full_word_guess,
    check_game_over,
    calculate_score,
    load_statistics,
    save_statistics,
    update_statistics,
    get_statistics_display,
    create_game_log
)
from ui.display import (
    print_welcome,
    get_category_choice,
    print_game_start,
    print_game_state,
    get_user_input,
    print_guess_result,
    print_game_over,
    print_statistics,
    ask_play_again,
    print_goodbye
)


def play_single_game(category=None):
    """
    Play a single game of hangman.
    
    Args:
        category: Optional category name for word selection
        
    Returns:
        Tuple of (game_state, score) or None if user quits
    """
    # Select word
    word, actual_category = select_random_word(category)
    
    if not word:
        print("Error: Could not load word list!")
        return None
    
    # Initialize game
    game_state = initialize_game_state(word, actual_category)
    
    # Print game start
    print_game_start(actual_category, len(word))
    
    # Main game loop
    while not game_state['game_over']:
        # Display current state
        print_game_state(game_state)
        
        # Get user input
        input_type, value = get_user_input()
        
        # Handle quit
        if input_type == 'quit':
            return None
        
        # Process letter guess
        elif input_type == 'letter':
            # Validate letter
            is_valid, error_msg = is_valid_letter_guess(value)
            
            if not is_valid:
                print(f"\n{error_msg}")
                continue
            
            # Process the guess
            result = process_letter_guess(game_state, value)
            print_guess_result(result)
        
        # Process full word guess
        elif input_type == 'full_word':
            if not value:
                print("\nPlease enter a word!")
                continue
            
            result = process_full_word_guess(game_state, value)
            print_guess_result(result)
        
        # Check if game is over
        check_game_over(game_state)
    
    # Calculate score
    if game_state['won']:
        score = calculate_score(len(word), game_state['wrong_guesses'])
    else:
        score = 0
    
    # Display final state
    print_game_state(game_state)
    
    return game_state, score


def main():
    """
    Main game loop - handles multiple games and statistics.
    """
    print_welcome()
    
    # Load statistics
    stats = load_statistics()
    
    # Get available categories
    categories_dict = get_available_categories()
    category_names = sorted(categories_dict.keys())
    
    if not category_names:
        print("Warning: No categories found. Using all words.")
        category_names = []
    
    # Main game loop
    while True:
        # Category selection
        if category_names:
            selected_category = get_category_choice(category_names)
            
            if selected_category == 'quit':
                break
        else:
            selected_category = None
        
        # Play game
        result = play_single_game(selected_category)
        
        # Check if user quit during game
        if result is None:
            break
        
        game_state, score = result
        
        # Update statistics
        stats = update_statistics(stats, game_state['won'], score)
        save_statistics(stats)
        
        # Create game log
        create_game_log(game_state, stats, score)
        
        # Display results
        print_game_over(game_state, score)
        
        # Display statistics
        stats_display = get_statistics_display(stats)
        print_statistics(stats_display)
        
        # Ask to play again
        if not ask_play_again():
            break
    
    # Goodbye message
    print_goodbye()


if __name__ == "__main__":
    main()