from datetime import datetime


def ask_int(prompt: str, min_val: int = None, max_val: int = None) -> int:
    while True:
        value = input(prompt)
        try:
            num = int(value)
            if min_val is not None and num < min_val:
                print(f"Please enter a number ≥ {min_val}.")
                continue
            if max_val is not None and num > max_val:
                print(f"Please enter a number ≤ {max_val}.")
                continue
            return num
        except ValueError:
            print("Please enter a valid number.")


def ask_float(prompt: str, min_val: float = None) -> float:
    while True:
        value = input(prompt)
        try:
            num = float(value)
            if min_val is not None and num < min_val:
                print(f"Please enter a value ≥ {min_val}.")
                continue
            return num
        except ValueError:
            print("Please enter a valid number (e.g., 1.5).")


def ask_date(prompt: str) -> str:
    """Ask for a date in YYYY-MM-DD format and validate."""
    while True:
        value = input(prompt + " (YYYY-MM-DD): ")
        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("Invalid date format. Please try again.")
