
"""
questions.py

Defines the Question class and stores the trivia question database.
Can be run directly to test Question objects with sample questions.
"""


class Question:
    """Represents a single multiple-choice trivia question dictionary."""

    def __init__(self, question_data: dict[str, str | list[str]]) -> None:
        # Store the full question dictionary on the instance.
        self.question_data: dict[str, str | list[str]] = question_data

    def is_correct(self, player_answer: str) -> bool:
        """Return True if player_answer matches the question's stored answer."""
        # Normalize both strings to ignore spaces and letter case.
        cleaned_player_answer: str = player_answer.strip().upper()
        correct_answer: str = str(self.question_data["answer"]).strip().upper()
        return cleaned_player_answer == correct_answer


"""This is the full set of trivia questions. It is a list of dictionaries."""

questions: list[dict[str, str | list[str]]] = [
    # ---------------------------- Geography ----------------------------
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


# Test the Question class using two sample dictionaries.
if __name__ == "__main__":

    sample_question_1 = {
        "question": "What is 2 + 2?",
        "choices": ["A) 3", "B) 4", "C) 5", "D) 6"],
        "answer": "B",
        "category": "Math",
        "difficulty": "Easy",
    }

    sample_question_2 = {
        "question": "What is the capital of Italy?",
        "choices": ["A) Paris", "B) London", "C) Rome", "D) Madrid"],
        "answer": "C",
        "category": "Geography",
        "difficulty": "Easy",
    }

    question_1 = Question(sample_question_1)
    question_2 = Question(sample_question_2)

    print("Testing Question 1:")
    print("Correct answer (B):", question_1.is_correct("B"))  # True
    print("Incorrect answer (A):", question_1.is_correct("A"))  # False

    print("Testing Question 2:")
    print("Correct answer (C):", question_2.is_correct("C"))  # True
    print("Incorrect answer (D):", question_2.is_correct("D"))  # False

