import unicodedata
from generator import generate_password


def normalize(text: str) -> str:
    return unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode('ascii')

def generate_username(name: str) -> str:
    if not name:
        raise ValueError("Name cannot be empty")
    
    normalized_name = normalize(name)
    parts = normalized_name.split()
    if len(parts) < 2:
        raise ValueError("Name must contain at least a first name and a last name")
    
    first_name: str = parts[0].lower()
    last_name: str = parts[-1].lower()
    username: str = f"{first_name[0]}{last_name}"

    return username

def process_employees(names: list[str]) -> list[dict[str, str]]:
    
    if not names:
        raise ValueError("Names list cannot be empty")
    
    accounts: list[dict[str, str]] = []
    seen_usernames: dict[str, int] = {}
    for name in names:
        try:
            username: str = generate_username(name)
            if username in seen_usernames:
                seen_usernames[username] += 1
                username = username + str(seen_usernames[username])
            else:
                seen_usernames[username] = 1
            accounts.append({"name": name, "username": username, "password": generate_password()})
        except ValueError as e:
            print(f"Skipping '{name}': {e}")

    return accounts

