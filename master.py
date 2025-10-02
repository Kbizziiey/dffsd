# mastermind.py

def compare_codes(secret: str, guess: str) -> tuple[int, int]:
    """
    Compare the secret code with a guess in Mastermind.

    Args:
        secret (str): A string of 4 characters representing the secret code.
        guess (str): A string of 4 characters representing the guessed code.

    Returns:
        tuple[int, int]: (correct, correct_ish)
            correct     -> number of pegs that are the right color and in the right place
            correct_ish -> number of pegs that are the right color but in the wrong place
    """
    if len(secret) != 4 or len(guess) != 4:
        raise ValueError("Both secret and guess must be strings of length 4.")

    # Count exact matches
    correct = sum(s == g for s, g in zip(secret, guess))

    # Count colors regardless of position
    secret_counts = {}
    guess_counts = {}
    for s, g in zip(secret, guess):
        if s != g:  # ignore exact matches for "correct_ish"
            secret_counts[s] = secret_counts.get(s, 0) + 1
            guess_counts[g] = guess_counts.get(g, 0) + 1

    # correct-ish = sum of minimum overlap of remaining colors
    correct_ish = sum(min(secret_counts.get(color, 0), guess_counts.get(color, 0)) 
                      for color in guess_counts)

    return correct, correct_ish
