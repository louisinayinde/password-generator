from batch import process_employees
from output import write_accounts_to_file

def main() : 
    employee_names = [
        "Alice Smith",
        "Bob Johnson",
        "Charlie Brown",
        "David Wilson",
        "Eve Davis",
        "Frank Miller",
        "Grace Lee",
        "Heidi Clark",
        "Ivan Garcia",
        "Judy Martinez",
        "Ignasse Garcia",
        "Igor Garcia",
    ]

    accounts = process_employees(employee_names)
    write_accounts_to_file(accounts, "employee_accounts.csv")

if __name__ == "__main__":
    main()