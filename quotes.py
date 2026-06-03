import random

QUOTES = [
    "The best way to predict the future is to create it. - Peter Drucker",
    "Believe you can and you're halfway there. - Theodore Roosevelt",
    "It does not matter how slowly you go as long as you do not stop. - Confucius",
    "The only impossible journey is the one you never begin. - Tony Robbins",
    "In the middle of every difficulty lies opportunity. - Albert Einstein",
    "Your limitation—it's only your imagination. - Unknown",
    "Push yourself, because no one else is going to do it for you. - Unknown",
]


def get_random_quote() -> str:
    """Return a randomly selected quote from the hardcoded list."""
    return random.choice(QUOTES)
