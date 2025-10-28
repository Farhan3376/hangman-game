"""
ASCII Art Module
Contains hangman drawings for different states (0-6 wrong guesses)
"""


def get_hangman_art(wrong_guesses):
    """
    Get ASCII art for hangman based on number of wrong guesses.
    
    Args:
        wrong_guesses: Number of wrong guesses (0-6)
        
    Returns:
        String containing the ASCII art for current hangman state
    """
    stages = [
        # Stage 0: No wrong guesses
        """
   +---+
   |   |
       |
       |
       |
       |
=========
""",
        # Stage 1: Head
        """
   +---+
   |   |
   O   |
       |
       |
       |
=========
""",
        # Stage 2: Body
        """
   +---+
   |   |
   O   |
   |   |
       |
       |
=========
""",
        # Stage 3: Left arm
        """
   +---+
   |   |
   O   |
  /|   |
       |
       |
=========
""",
        # Stage 4: Right arm
        """
   +---+
   |   |
   O   |
  /|\\  |
       |
       |
=========
""",
        # Stage 5: Left leg
        """
   +---+
   |   |
   O   |
  /|\\  |
  /    |
       |
=========
""",
        # Stage 6: Right leg (game over)
        """
   +---+
   |   |
   O   |
  /|\\  |
  / \\  |
       |
=========
"""
    ]
    
    if 0 <= wrong_guesses <= 6:
        return stages[wrong_guesses]
    return stages[0]


def get_hangman_state_description(wrong_guesses):
    """
    Get a description of the current hangman state.
    
    Args:
        wrong_guesses: Number of wrong guesses (0-6)
        
    Returns:
        String describing the current state
    """
    descriptions = {
        0: "No mistakes yet!",
        1: "Head added",
        2: "Body added",
        3: "Left arm added",
        4: "Right arm added",
        5: "Left leg added",
        6: "Right leg added - Game Over!"
    }
    
    return descriptions.get(wrong_guesses, "Unknown state")