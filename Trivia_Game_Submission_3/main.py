"""
main.py

Roland, Gabby, Abir

A multiple-choice trivia game. The player picks a category and difficulty,
is shown the matching questions in a random order, types the letter of their
answer to each one, and the game keeps track of how many they got right.
"""

import random   # Select questions in a random order.
import time # Measure how long the player takes to answer each question.

from menus import choose_from_menu, choose_replay_option    # For category, difficulty, and replay selections.

# Question class, question objects, and available menu options.
from questions import (
    Question,
    category_options,
    difficulty_options,
    question_objects,
)

# Import functions and the file path used to manage saved high scores.
from storage import (
    HIGH_SCORE_FILE,
    display_high_scores,
    load_best_accuracy,
    reset_high_scores,
    save_best_accuracy,
)

# Set the maximum allowed time for answering each question in seconds.
QUESTION_TIME_LIMIT: int = 15


def main() -> None:
    """
    Run the trivia game from category selection through the end of a round.

    Returns
    -------
    None
        Runs the game, displays results, and handles replay or exit.

    Raises
    ------
    EOFError
        If input ends before the player completes a prompt.
    UnicodeDecodeError
        If the saved high-score file contains invalid UTF-8 text.
    """

    print("+-----------------------------------------------------------------+")
    print("|                    Welcome to the Trivia Game!                  |")
    print("|    Answer each question by typing the letter of your choice.    |")
    print("+-----------------------------------------------------------------+")
    print()

    play_again: str = "Y"

    while play_again == "Y":

        # Reset all round statistics before starting a new round.
        score: int = 0
        question_number: int = 0
        streak: int = 0
        correct_answers: int = 0

        # Ask for a category and store the user's selection.
        category: str = choose_from_menu("Choose a category:", category_options)
        print()

        # Ask for a difficulty and store the user's selection.
        difficulty: str = choose_from_menu("Choose a difficulty:", difficulty_options)
        print()

        # Keep only the questions matching the selected filters.
        question_pool: list[Question] = []

        for question in question_objects:
            question_category: str = question.data["category"]
            question_difficulty: str = question.data["difficulty"]

            category_matches: bool = (category == "All Categories" or question_category == category)

            difficulty_matches: bool = (difficulty == "All difficulties" or question_difficulty == difficulty)

            if category_matches and difficulty_matches:
                question_pool.append(question)

        # Save the total before removing questions from the pool.
        total_questions: int = len(question_pool)

        # Prevent the game from continuing with an empty question pool.
        if total_questions == 0:
            print("Sorry, there are no questions for that category and difficulty. Please choose again.")
            print()
            continue

        # Remove each randomly selected question to prevent repeats.
        while question_pool:
            random_position: int = random.randrange(len(question_pool))

            current_question: Question = question_pool.pop(random_position)

            current_category: str = current_question.data["category"]
            current_difficulty: str = current_question.data["difficulty"]
            question_text: str = current_question.data["question"]
            choices: list[str] = current_question.data["choices"]
            correct_answer: str = current_question.data["answer"]

            print(
                f"Question {question_number + 1}"
                f" [{current_category} - {current_difficulty}]: "
                f"{question_text}"
            )

            # Display each answer choice on its own line.
            for choice in choices:
                print(choice)

            # Get the valid answer letters from the question's choices.
            valid_letters: list[str] = [choice[0] for choice in choices]

            # Start the timer before asking for the player's answer.
            start_time: float = time.monotonic()
            answer: str = input("Your answer (just the letter): ").strip().upper()

            # Keep prompting until the player enters a valid answer.
            while answer not in valid_letters:
                print(
                    f"'{answer}' isn't one of the choices. "
                    f"Please enter one of: {', '.join(valid_letters)}"
                )
                answer = input("Your answer (just the letter): ").strip().upper()

            # Check the elapsed time after a valid answer is submitted.
            elapsed_time: float = time.monotonic() - start_time

            if elapsed_time > QUESTION_TIME_LIMIT:
                print(f"Time's up! You took {elapsed_time:.1f} seconds.")
                print(f"The correct answer was {correct_answer}.")
                streak = 0

            elif current_question.is_correct(answer):
                correct_answers += 1
                streak += 1
                points: int = 10

                # Award an increasing bonus for consecutive correct answers.
                if streak >= 3:
                    bonus: int = (streak - 2) * 2
                    points += bonus

                    print(
                        f"{streak} question streak!"
                        f" Bonus +{bonus} points!"
                    )

                score += points
                print(f"Correct! +{points} points")

            else:
                print(
                    f"Sorry, that's incorrect. "
                    f"The correct answer was {correct_answer}."
                )
                streak = 0

            print()
            question_number += 1

        # Display the final results after all questions have been answered.
        print("+-----------------------------------------------------------------+")
        print(f"You finished with {score} points!")
        print(f"Correct answers: {correct_answers}/{total_questions}")

        if score == 0:
            print("When your parents dropped you off at the bus stop, did you even get on?")

        elif correct_answers == total_questions:
            print("You got the perfect score!")

        else:
            print("You could've done better, but at least you did better than zero.")

        # Calculate accuracy using correct answers, not points.
        current_accuracy: float = (correct_answers / total_questions) * 100.0

        previous_best: float = load_best_accuracy(HIGH_SCORE_FILE, category, difficulty)

        print(f"This round's accuracy: {current_accuracy:.1f}%")

        # Save the new record only when the player beats their previous best.
        if current_accuracy > previous_best:
            if save_best_accuracy(HIGH_SCORE_FILE, current_accuracy, category, difficulty):
                print(
                    f"New personal best saved: "
                    f"{current_accuracy:.1f}%!"
                )
                print('Your high score has been added to "Your Trivia High Score.txt"')
            else:
                print("You achieved a new personal best, but the record could not be saved.")

        else:
            print(f"Personal best accuracy: {previous_best:.1f}%")

        print("+-----------------------------------------------------------------+")
        print()

        # Display saved scores after the round.
        display_high_scores(HIGH_SCORE_FILE)
        print()

        # Ask whether the player wants another round.
        play_again = choose_replay_option()

        # Delete saved scores when requested, then ask for another choice.
        while play_again == "D":
            reset_high_scores(HIGH_SCORE_FILE)
            print()
            play_again = choose_replay_option()

    print()
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
