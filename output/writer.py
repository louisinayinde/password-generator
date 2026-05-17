import csv
import os

def write_accounts_to_file(accounts: list[dict[str, str]], filename: str) -> None:
    if not accounts:
        raise ValueError("Accounts list cannot be empty")
    
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=["name", "username", "password"])
        writer.writeheader()
        writer.writerows(accounts)    
        
    os.chmod(filename, 0o600)  # Set file permissions to be readable and writable only by the owner

