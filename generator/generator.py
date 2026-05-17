import random
import secrets
import string

from core import MIN_LENGTH, DEFAULT_LENGTH, MIN_UPPERCASE, MIN_DIGITS, SPECIAL_CHARACTERS

def generate_password(length=DEFAULT_LENGTH) -> str:
    if length < MIN_LENGTH:
        raise ValueError(f"Password length must be at least {MIN_LENGTH} characters.")
    
    password: list[str] = []

    # Add uppercase letters
    for _ in range(MIN_UPPERCASE):
        password.append(secrets.choice(string.ascii_uppercase))
    
    # Add digits
    for _ in range(MIN_DIGITS):
        password.append(secrets.choice(string.digits))

    # Add special characters
    password.append(secrets.choice(SPECIAL_CHARACTERS))
                    
    # Fill the remaining length with a mix of all character types
    while len(password) < length:
        password.append(secrets.choice(string.ascii_letters + string.digits + SPECIAL_CHARACTERS))

    # Shuffle the password list to ensure randomness
    random.SystemRandom().shuffle(password)

    return ''.join(password)