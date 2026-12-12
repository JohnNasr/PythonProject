def display_options():
    """Displays the cafe's options."""
    print("\n --- OPTIONS ---")
    print("1. Register")
    print("2. Login")
    print("3. Add Credit")
    print("4. Start Session")
    print("5. End Session")
    print("6. Show stations")
    print("7. Exit")


def get_players_choice():
    """Ask the player to pick an option from the options menu."""
    choice = input("Pick an option: ")
    return choice