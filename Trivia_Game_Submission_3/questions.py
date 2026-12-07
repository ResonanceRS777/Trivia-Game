"""
questions.py

Defines the QuestionData structure and Question class used to represent
and check trivia questions. Stores the complete database of 27 questions
organized by category and difficulty, creates Question objects from the
database, and provides the category and difficulty menu options.

Can also be run directly to test Question objects.
"""

from typing import TypedDict


class QuestionData(TypedDict):
    """
    Store the information belonging to one trivia question.

    Attributes
    ----------
    question : str
        The text of the trivia question.
    choices : list[str]
        The four multiple-choice answers.
    answer : str
        The letter corresponding to the correct answer.
    category : str
        The category the question belongs to.
    difficulty : str
        The difficulty level of the question.
    """

    question: str
    choices: list[str]
    answer: str
    category: str
    difficulty: str


class Question:
    """
    Represent a single multiple-choice trivia question.

    Attributes
    ----------
    data : QuestionData
        The dictionary containing the question's information.
    """

    def __init__(self, question_data: QuestionData) -> None:
        """
        Initialize a Question object.

        Parameters
        ----------
        question_data : QuestionData
            The dictionary containing the question's information.
        """
        self.data: QuestionData = question_data

    def is_correct(self, player_answer: str) -> bool:
        """
        Check whether the player's answer matches the correct answer.

        Parameters
        ----------
        player_answer : str
            The letter selected by the player.

        Returns
        -------
        bool
            True if the answer is correct, otherwise False.
        """
        cleaned_player_answer: str = player_answer.strip().upper()
        correct_answer: str = self.data["answer"].strip().upper()

        return cleaned_player_answer == correct_answer


"""This is the full set of trivia questions. It is a list of dictionaries."""
questions: list[QuestionData] = [    # ---------------------------- Geography ----------------------------
    {
        "question": "What is the capital of France?",
        "choices": [
            "A) Berlin",
            "B) Madrid",
            "C) Paris",
            "D) Rome",
        ],
        "answer": "C",
        "category": "Geography",
        "difficulty": "Easy",
    },
    {
        "question": "How many continents are there?",
        "choices": [
            "A) 5",
            "B) 6",
            "C) 7",
            "D) 8",
        ],
        "answer": "C",
        "category": "Geography",
        "difficulty": "Easy",
    },
    {
        "question": "Which is the largest ocean on Earth?",
        "choices": [
            "A) Atlantic Ocean",
            "B) Pacific Ocean",
            "C) Indian Ocean",
            "D) Arctic Ocean",
        ],
        "answer": "B",
        "category": "Geography",
        "difficulty": "Easy",
    },
    {
        "question": "Which river is widely recognized as the longest river in the world?",
        "choices": [
            "A) Nile River",
            "B) Amazon River",
            "C) Yangtze River",
            "D) Mississippi River",
        ],
        "answer": "A",
        "category": "Geography",
        "difficulty": "Medium",
    },
    {
        "question": "What is the capital of Australia?",
        "choices": [
            "A) Sydney",
            "B) Melbourne",
            "C) Canberra",
            "D) Perth",
        ],
        "answer": "C",
        "category": "Geography",
        "difficulty": "Medium",
    },
    {
        "question": "Which desert is the largest hot desert in the world?",
        "choices": [
            "A) Gobi Desert",
            "B) Sahara Desert",
            "C) Kalahari Desert",
            "D) Arabian Desert",
        ],
        "answer": "B",
        "category": "Geography",
        "difficulty": "Medium",
    },
    {
        "question": "Which mountain range is the longest on land?",
        "choices": [
            "A) Rocky Mountains",
            "B) Himalayas",
            "C) Andes",
            "D) Alps",
        ],
        "answer": "C",
        "category": "Geography",
        "difficulty": "Hard",
    },
    {
        "question": "Which two countries share the longest international border?",
        "choices": [
            "A) Russia and China",
            "B) Canada and the United States",
            "C) Argentina and Chile",
            "D) India and Pakistan",
        ],
        "answer": "B",
        "category": "Geography",
        "difficulty": "Hard",
    },
    {
        "question": "Which is the deepest lake in the world?",
        "choices": [
            "A) Lake Superior",
            "B) Lake Victoria",
            "C) Lake Tanganyika",
            "D) Lake Baikal",
        ],
        "answer": "D",
        "category": "Geography",
        "difficulty": "Hard",
    },

    # ---------------------------- Science ----------------------------
    {
        "question": "Which planet is known as the Red Planet?",
        "choices": [
            "A) Venus",
            "B) Mars",
            "C) Jupiter",
            "D) Saturn",
        ],
        "answer": "B",
        "category": "Science",
        "difficulty": "Easy",
    },
    {
        "question": "Which gas do plants absorb from the air to make food during photosynthesis?",
        "choices": [
            "A) Oxygen",
            "B) Nitrogen",
            "C) Carbon dioxide",
            "D) Argon",
        ],
        "answer": "C",
        "category": "Science",
        "difficulty": "Easy",
    },
    {
        "question": "At sea level, water boils at what temperature in degrees Celsius?",
        "choices": [
            "A) 90",
            "B) 100",
            "C) 212",
            "D) 50",
        ],
        "answer": "B",
        "category": "Science",
        "difficulty": "Easy",
    },
    {
        "question": "What is the chemical symbol for gold?",
        "choices": [
            "A) Go",
            "B) Gd",
            "C) Ag",
            "D) Au",
        ],
        "answer": "D",
        "category": "Science",
        "difficulty": "Medium",
    },
    {
        "question": 'Which cellular organelle is famously known as the "powerhouse of the cell?"',
        "choices": [
            "A) Nucleus",
            "B) Ribosome",
            "C) Mitochondria",
            "D) Endoplasmic reticulum",
        ],
        "answer": "C",
        "category": "Science",
        "difficulty": "Medium",
    },
    {
        "question": "What is the most abundant gas in Earth's atmosphere?",
        "choices": [
            "A) Oxygen",
            "B) Nitrogen",
            "C) Carbon dioxide",
            "D) Argon",
        ],
        "answer": "B",
        "category": "Science",
        "difficulty": "Medium",
    },
    {
        "question": (
            "Which physicist revolutionized modern physics with the publication "
            "of the theory of general relativity in 1915?"
        ),
        "choices": [
            "A) Albert Einstein",
            "B) Isaac Newton",
            "C) Niels Bohr",
            "D) Henri Matisse",
        ],
        "answer": "A",
        "category": "Science",
        "difficulty": "Hard",
    },
    {
        "question": "What is the most abundant element in the universe?",
        "choices": [
            "A) Helium",
            "B) Hydrogen",
            "C) Oxygen",
            "D) Carbon",
        ],
        "answer": "B",
        "category": "Science",
        "difficulty": "Hard",
    },
    {
        "question": "What is the SI unit of electrical resistance?",
        "choices": [
            "A) Volt",
            "B) Watt",
            "C) Ohm",
            "D) Ampere",
        ],
        "answer": "C",
        "category": "Science",
        "difficulty": "Hard",
    },

    # ---------------------------- Technology ----------------------------
    {
        "question": "What does CPU stand for?",
        "choices": [
            "A) Central Processing Unit",
            "B) Computer Personal Unit",
            "C) Central Program Utility",
            "D) Core Processing Unit",
        ],
        "answer": "A",
        "category": "Technology",
        "difficulty": "Easy",
    },
    {
        "question": "What does USB stand for?",
        "choices": [
            "A) United System Board",
            "B) Universal Serial Bus",
            "C) Unified Software Backup",
            "D) Universal Storage Block",
        ],
        "answer": "B",
        "category": "Technology",
        "difficulty": "Easy",
    },
    {
        "question": 'What does the "www" in a website address stand for?',
        "choices": [
            "A) Wide World Web",
            "B) World Web Wide",
            "C) World Wide Web",
            "D) Web World Wide",
        ],
        "answer": "C",
        "category": "Technology",
        "difficulty": "Easy",
    },
    {
        "question": "What does HTML stand for?",
        "choices": [
            "A) High Transfer Markup Language",
            "B) HyperText Machine Language",
            "C) Home Tool Markup Language",
            "D) HyperText Markup Language",
        ],
        "answer": "D",
        "category": "Technology",
        "difficulty": "Medium",
    },
    {
        "question": "How many bits are in one byte?",
        "choices": [
            "A) 4",
            "B) 8",
            "C) 16",
            "D) 32",
        ],
        "answer": "B",
        "category": "Technology",
        "difficulty": "Medium",
    },
    {
        "question": "Which type of computer memory loses its contents when the power is turned off?",
        "choices": [
            "A) Hard disk",
            "B) SSD",
            "C) RAM",
            "D) USB flash drive",
        ],
        "answer": "C",
        "category": "Technology",
        "difficulty": "Medium",
    },
    {
        "question": "Who created the Python programming language?",
        "choices": [
            "A) Linus Torvalds",
            "B) Guido van Rossum",
            "C) James Gosling",
            "D) Bjarne Stroustrup",
        ],
        "answer": "B",
        "category": "Technology",
        "difficulty": "Hard",
    },
    {
        "question": "In networking, what does DNS stand for?",
        "choices": [
            "A) Digital Network Service",
            "B) Data Naming Standard",
            "C) Domain Name System",
            "D) Dynamic Node Server",
        ],
        "answer": "C",
        "category": "Technology",
        "difficulty": "Hard",
    },
    {
        "question": "What is the binary number 11010 equal to in decimal?",
        "choices": [
            "A) 22",
            "B) 26",
            "C) 28",
            "D) 30",
        ],
        "answer": "B",
        "category": "Technology",
        "difficulty": "Hard",
    },
]

# Create Question objects from the question database.
question_objects: list[Question] = [Question(question_data) for question_data in questions]

# Available category options.
category_options: list[str] = [
    "All Categories",
    "Geography",
    "Science",
    "Technology",
]

# Available difficulty options.
difficulty_options: list[str] = [
    "All difficulties",
    "Easy",
    "Medium",
    "Hard",
]
# Run these tests only when questions.py is executed directly.
if __name__ == "__main__":

    # Create the first sample question using the QuestionData structure.
    sample_question_1: QuestionData = {
        "question": "What is 2 + 2?",
        "choices": ["A) 3", "B) 4", "C) 5", "D) 6"],
        "answer": "B",
        "category": "Math",
        "difficulty": "Easy",
    }

    # Create a second sample question to test a different set of answers.
    sample_question_2: QuestionData = {
        "question": "What is the capital of Italy?",
        "choices": ["A) Paris", "B) London", "C) Rome", "D) Madrid"],
        "answer": "C",
        "category": "Geography",
        "difficulty": "Easy",
    }

    # Create Question objects using the sample question dictionaries.
    question_1: Question = Question(sample_question_1)
    question_2: Question = Question(sample_question_2)

    # Test whether the Question class correctly identifies answers.
    print("Testing Question 1:")
    print("Correct answer (B):", question_1.is_correct("B"))  # Expected: True
    print("Incorrect answer (A):", question_1.is_correct("A"))  # Expected: False

    # Test the second Question object with correct and incorrect answers.
    print("Testing Question 2:")
    print("Correct answer (C):", question_2.is_correct("C"))  # Expected: True
    print("Incorrect answer (D):", question_2.is_correct("D"))  # Expected: False
