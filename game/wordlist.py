"""
Wordlist Module
Handles word loading from files and random word selection
"""

import random
from pathlib import Path


def load_words_from_file(filepath):
    """
    Load words from a text file, one word per line.
    
    Args:
        filepath: Path object or string path to the word file
        
    Returns:
        List of words (strings), stripped and lowercased
    """
    filepath = Path(filepath)
    if not filepath.exists():
        return []
    
    with open(filepath, 'r', encoding='utf-8') as f:
        words = [line.strip().lower() for line in f if line.strip()]
    
    return words


def get_available_categories():
    """
    Get list of available categories by checking the categories folder.
    
    Returns:
        Dictionary mapping category names to their file paths
    """
    categories_dir = Path(__file__).parent.parent / 'words' / 'categories'
    categories = {}
    
    if categories_dir.exists():
        for file in categories_dir.glob('*.txt'):
            category_name = file.stem.capitalize()
            categories[category_name] = file
    
    return categories


def load_all_words():
    """
    Load all words from the main words.txt file.
    
    Returns:
        List of all words
    """
    words_file = Path(__file__).parent.parent / 'words' / 'words.txt'
    return load_words_from_file(words_file)


def load_category_words(category):
    """
    Load words from a specific category file.
    
    Args:
        category: Category name (e.g., 'Animals', 'Countries')
        
    Returns:
        List of words from that category, or empty list if not found
    """
    categories = get_available_categories()
    
    if category in categories:
        return load_words_from_file(categories[category])
    
    return []


def select_random_word(category=None):
    """
    Select a random word from either a specific category or all words.
    
    Args:
        category: Optional category name. If None, select from all words.
        
    Returns:
        Tuple of (selected_word, actual_category_used)
    """
    if category:
        words = load_category_words(category)
        if not words:
            # Fallback to all words if category not found
            words = load_all_words()
            category = "All"
    else:
        words = load_all_words()
        category = "All"
    
    if not words:
        return None, None
    
    word = random.choice(words)
    return word, category