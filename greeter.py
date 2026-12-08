"""Simple time-of-day Greeter script."""

from datetime import datetime


def get_greeting(name, hour):
    """Return a greeting message based on the person's name and the hour (0-23)."""
    clean_name = name.strip()
    if clean_name == "":
        clean_name = "World"

    if 5 <= hour < 12:
        return f"Good morning, {clean_name}!"
    elif 12 <= hour < 17:
        return f"Good afternoon, {clean_name}!"
    elif 17 <= hour < 21:
        return f"Good evening, {clean_name}!"
    else:
        return f"Good night, {clean_name}!"


def main():
    """Ask for a name and print a time-of-day greeting."""
    name = input("Enter your name (leave blank for World): ")
    current_hour = datetime.now().hour
    message = get_greeting(name, current_hour)
    print(message)


if __name__ == "__main__":
    main()
