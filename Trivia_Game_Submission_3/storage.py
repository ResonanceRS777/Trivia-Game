"""
storage.py

Manages the trivia game's saved high-score records using a text file.
Provides functions to load the highest accuracy for a selected category
and difficulty, save new records with timestamps, display saved scores,
and delete all saved records.
"""

from datetime import datetime   # Gives datetime.now() so each saved score can be stamped with the date and time it was set.
from pathlib import Path    # Most efficient method for creating files on the user's computer.

HIGH_SCORE_FILE: Path = Path(__file__).with_name("Your Trivia High Score.txt")

def load_best_accuracy(filename: Path, category: str, difficulty: str) -> float:
    """
    Find the highest saved accuracy for the selected category and difficulty.

    Parameters
    ----------
    filename : Path
        Path to the file containing saved high-score records.
    category : str
        Category whose saved accuracy should be retrieved.
    difficulty : str
        Difficulty whose saved accuracy should be retrieved.

    Returns
    -------
    float
        The highest valid saved accuracy, or 0.0 if no matching record exists.

    Raises
    ------
    UnicodeDecodeError
        If the high-score file contains text that cannot be decoded as UTF-8.
    """

    best_accuracy: float = 0.0

    try:    # Load the saved best accuracy, or return zero if no valid record exists.
        with filename.open("r", encoding = "utf-8") as score_file:  # Opens the high-score file for reading and close it when finished.
            for line in score_file:
                # Split the saved record into its separate fields.
                parts: list[str] = line.split("|", maxsplit = 3)

                # Ignore records that do not contain all required fields.
                if len(parts) < 4:
                    continue

                # Extract the saved category and difficulty.
                saved_category: str = parts[1].partition(":")[2].strip()
                saved_difficulty: str = parts[2].partition(":")[2].strip()

                # Only compare scores from the same category and difficulty.
                if (saved_category != category or saved_difficulty != difficulty):
                    continue

                # Extracts the percentage from the beginning of the record.
                number_text: str = parts[0].replace("%", "").strip()

                try:
                    saved_accuracy: float = float(number_text)

                except ValueError:
                    continue

                # Keeps the highest valid accuracy for this selection.
                if 0.0 <= saved_accuracy <= 100.0 and saved_accuracy > best_accuracy:
                    best_accuracy = saved_accuracy

    except FileNotFoundError:
        return 0.0  # A missing file simply means the player has not set a saved record yet.

    except OSError:   # Handles file errors without crashing the game.
        print("The saved record could not be read; starting without a saved record.")
        return 0.0

    return best_accuracy

def save_best_accuracy(filename: Path, accuracy: float, category: str, difficulty: str) -> bool:
    """
    Save a high-score record with its category, difficulty, and timestamp.

    Parameters
    ----------
    filename : Path
        Path to the file where the record will be saved.
    accuracy : float
        Accuracy percentage achieved by the player.
    category : str
        Category associated with the saved result.
    difficulty : str
        Difficulty associated with the saved result.

    Returns
    -------
    bool
        True if the record was saved successfully; otherwise, False.
    """

    timestamp: str = datetime.now().strftime("%m/%d/%Y %I:%M %p")

    # Save a new best accuracy and report whether the save succeeded.
    try:
        # Add a newline only when a non-empty score file already exists.
        separator: str = ""
        if filename.exists() and filename.stat().st_size > 0:
            separator = "\n"

        # Append the new record instead of overwriting previously saved scores.
        with filename.open("a", encoding = "utf-8") as score_file:
            score_file.write(
                f"{separator}{accuracy:.2f}% | Category: {category}"
                f" | Difficulty: {difficulty} | {timestamp}"
            )
        return True

    except OSError:
        return False    # The lets the game remain playable even if the file is read-only.


def reset_high_scores(filename: Path) -> None:
    """
    Ask for confirmation and delete all saved high-score records.

    Parameters
    ----------
    filename : Path
        Path to the file containing saved high-score records.

    Returns
    -------
    None
        Deletes the file if confirmed, or leaves it unchanged if cancelled.

    Raises
    ------
    EOFError
        If the input stream closes before confirmation is received.
    """

    # If the user doesn't have a file to delete, it will tell them so.
    if not filename.exists():
        print("There are no saved high scores to delete.")
        return

    confirm: str = input("Delete ALL saved high scores? This can't be undone. (Y/N): ").strip().upper()

    if confirm != "Y":
        print("Nothing was deleted.")
        return

    try:
        # Clear saved scores while keeping the file available for future records.
        filename.unlink()
        print("All saved high scores have been deleted.")
    # Prevents the game from crashing.
    except OSError:
        print("The saved high scores could not be deleted.")


def display_high_scores(filename: Path) -> None:
    """
    Read and display all saved high-score records.

    Parameters
    ----------
    filename : Path
        Path to the file containing saved high-score records.

    Returns
    -------
    None
        Displays the saved records or an appropriate message if none exist.

    Raises
    ------
    UnicodeDecodeError
        If the high-score file contains text that cannot be decoded as UTF-8.
    """

    # Print the high-score section heading.
    print("\n===== SAVED HIGH SCORES =====\n")

    try:
        # Open the high-score file and read all saved records.
        with filename.open("r", encoding="utf-8") as score_file:
            # Remove whitespace and skip any empty lines.
            records: list[str] = [line.strip() for line in score_file if line.strip()]

        # Check whether the file contains any saved records.
        if not records:
            print("There are no saved high scores.")
            return

        # Print each saved high-score record.
        for record in records:
            print(record)

    except FileNotFoundError:
        # Display a message if the high-score file does not exist.
        print("There are no saved high scores.")

    except OSError:
        # Display an error message if the file cannot be read.
        print("The saved high scores could not be read.")
