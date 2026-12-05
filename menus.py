"""
menus.py

Menu functions for the trivia game.
"""

def choose_from_menu(title: str, options: list[str]) -> str:
    """
    Display a numbered menu and returns the selected option.
    """

    print(title)

    for position, option in enumerate(options, start=1):
        print(f"    {position}) {option}")

    # Keep prompting until a valid response is entered.
    while True:
        choice: str = input("Your choice number: ").strip()

        try:
            selected_number: int = int(choice)
        except ValueError:
            print("Please enter a whole-number menu choice.")
            continue

        if 1 <= selected_number <= len(options):
            return options[selected_number - 1]

        print(f"Please enter a number from 1 to {len(options)}")


def choose_replay_option() -> str:
    """
    Asks whether the player wants to play again.

    Returns:
        A validated response of Y, N, or D.
    """

    # Keeps asking the player until they enter a valid choice.
    while True:
        choice: str = input(
            "Do you want to play again? (Y/N, or D to delete all saved high scores): "
        ).strip().upper()

        # Returns the validated response.
        if choice in ("Y", "N", "D"):
            return choice

        print("Invalid choice. Please enter Y, N, or D.")
