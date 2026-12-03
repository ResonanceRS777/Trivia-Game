"""Question bank and category/difficulty filtering for the trivia game."""

from question import Question


CATEGORIES: tuple[str, ...] = ("Geography", "Science", "Technology")
DIFFICULTIES: tuple[str, ...] = ("Easy", "Medium", "Hard")


QUESTIONS: list[Question] = [
    Question(
        text='What is the capital of France?',
        choices=[
            'Berlin',
            'Madrid',
            'Paris',
            'Rome',
        ],
        correct_answer='Paris',
        category='Geography',
        difficulty='Easy',
        explanation=(
            'Paris is the capital and largest city of France. It is located in '
            'the north-central part of the country.'
        ),
    ),
    Question(
        text='How many continents are there?',
        choices=[
            '5',
            '6',
            '7',
            '8',
        ],
        correct_answer='7',
        category='Geography',
        difficulty='Easy',
        explanation=(
            'The commonly used seven-continent model counts Africa, Antarctica, '
            'Asia, Europe, North America, Australia/Oceania, and South America.'
        ),
    ),
    Question(
        text='Which is the largest ocean on Earth?',
        choices=[
            'Atlantic Ocean',
            'Pacific Ocean',
            'Indian Ocean',
            'Arctic Ocean',
        ],
        correct_answer='Pacific Ocean',
        category='Geography',
        difficulty='Easy',
        explanation=(
            'The Pacific Ocean is the largest and deepest ocean on Earth, '
            'covering more area than all of Earth’s land combined.'
        ),
    ),
    Question(
        text=(
            'Which river is most commonly recognized as the longest river in '
            'the world?'
        ),
        choices=[
            'Nile River',
            'Amazon River',
            'Yangtze River',
            'Mississippi River',
        ],
        correct_answer='Nile River',
        category='Geography',
        difficulty='Medium',
        explanation=(
            'The Nile is traditionally listed as the world’s longest river, '
            'although some measurements and studies argue that the Amazon may be '
            'longer.'
        ),
    ),
    Question(
        text='What is the capital of Australia?',
        choices=[
            'Sydney',
            'Melbourne',
            'Canberra',
            'Perth',
        ],
        correct_answer='Canberra',
        category='Geography',
        difficulty='Medium',
        explanation=(
            'Canberra is Australia’s capital. Sydney and Melbourne are larger '
            'and better-known cities, but neither is the national capital.'
        ),
    ),
    Question(
        text='Which desert is the largest hot desert in the world?',
        choices=[
            'Gobi Desert',
            'Sahara Desert',
            'Kalahari Desert',
            'Arabian Desert',
        ],
        correct_answer='Sahara Desert',
        category='Geography',
        difficulty='Medium',
        explanation=(
            'The Sahara is the largest hot desert. Antarctica is larger '
            'overall, but it is a cold desert.'
        ),
    ),
    Question(
        text='Which mountain range is the longest on land?',
        choices=[
            'Rocky Mountains',
            'Himalayas',
            'Andes',
            'Alps',
        ],
        correct_answer='Andes',
        category='Geography',
        difficulty='Hard',
        explanation=(
            'The Andes form the longest continental mountain range, running '
            'along the western edge of South America.'
        ),
    ),
    Question(
        text='Which two countries share the longest international border?',
        choices=[
            'Russia and China',
            'Canada and the United States',
            'Argentina and Chile',
            'India and Pakistan',
        ],
        correct_answer='Canada and the United States',
        category='Geography',
        difficulty='Hard',
        explanation=(
            'Canada and the United States share the longest international land '
            'border between two countries.'
        ),
    ),
    Question(
        text='Which is the deepest lake in the world?',
        choices=[
            'Lake Superior',
            'Lake Victoria',
            'Lake Tanganyika',
            'Lake Baikal',
        ],
        correct_answer='Lake Baikal',
        category='Geography',
        difficulty='Hard',
        explanation=(
            'Lake Baikal in Siberia is the world’s deepest freshwater lake and '
            'contains a large share of the planet’s unfrozen surface fresh '
            'water.'
        ),
    ),
    Question(
        text='Which planet is known as the Red Planet?',
        choices=[
            'Venus',
            'Mars',
            'Jupiter',
            'Saturn',
        ],
        correct_answer='Mars',
        category='Science',
        difficulty='Easy',
        explanation=(
            'Mars appears reddish because iron minerals in its soil and dust '
            'have oxidized, producing iron oxides similar to rust.'
        ),
    ),
    Question(
        text=(
            'Which gas do plants absorb from the air to make food during '
            'photosynthesis?'
        ),
        choices=[
            'Oxygen',
            'Nitrogen',
            'Carbon dioxide',
            'Argon',
        ],
        correct_answer='Carbon dioxide',
        category='Science',
        difficulty='Easy',
        explanation=(
            'Plants take in carbon dioxide during photosynthesis and use light '
            'energy to help convert it and water into sugars.'
        ),
    ),
    Question(
        text='At sea level, water boils at what temperature in degrees Celsius?',
        choices=[
            '90',
            '100',
            '212',
            '50',
        ],
        correct_answer='100',
        category='Science',
        difficulty='Easy',
        explanation=(
            'At standard atmospheric pressure near sea level, pure water boils '
            'at 100 degrees Celsius. Boiling temperature changes with pressure.'
        ),
    ),
    Question(
        text='What is the chemical symbol for gold?',
        choices=[
            'Go',
            'Gd',
            'Ag',
            'Au',
        ],
        correct_answer='Au',
        category='Science',
        difficulty='Medium',
        explanation=(
            'Au comes from the Latin name for gold, aurum. The chemical symbol '
            'is not based on the English spelling.'
        ),
    ),
    Question(
        text=(
            'Which cellular organelle is famously known as the "powerhouse of '
            'the cell?"'
        ),
        choices=[
            'Nucleus',
            'Ribosome',
            'Mitochondria',
            'Endoplasmic reticulum',
        ],
        correct_answer='Mitochondria',
        category='Science',
        difficulty='Medium',
        explanation=(
            'Mitochondria are major sites of cellular respiration, which '
            'releases usable energy from nutrients in many eukaryotic cells.'
        ),
    ),
    Question(
        text="What is the most abundant gas in Earth's atmosphere?",
        choices=[
            'Oxygen',
            'Nitrogen',
            'Carbon dioxide',
            'Argon',
        ],
        correct_answer='Nitrogen',
        category='Science',
        difficulty='Medium',
        explanation=(
            'Nitrogen makes up about 78 percent of Earth’s dry atmosphere, '
            'making it the most abundant atmospheric gas.'
        ),
    ),
    Question(
        text=(
            'Which physicist revolutionized modern physics with the publication '
            'of the theory of general relativity in 1915?'
        ),
        choices=[
            'Albert Einstein',
            'Isaac Newton',
            'Niels Bohr',
            'Max Planck',
        ],
        correct_answer='Albert Einstein',
        category='Science',
        difficulty='Hard',
        explanation=(
            'Albert Einstein published the field equations of general '
            'relativity in 1915. The theory describes gravity as the curvature '
            'of spacetime.'
        ),
    ),
    Question(
        text='What is the most abundant element in the universe?',
        choices=[
            'Helium',
            'Hydrogen',
            'Oxygen',
            'Carbon',
        ],
        correct_answer='Hydrogen',
        category='Science',
        difficulty='Hard',
        explanation=(
            'Hydrogen is the most abundant element in the universe, largely '
            'because it was produced in great quantities during the early '
            'universe.'
        ),
    ),
    Question(
        text='What is the SI unit of electrical resistance?',
        choices=[
            'Volt',
            'Watt',
            'Ohm',
            'Ampere',
        ],
        correct_answer='Ohm',
        category='Science',
        difficulty='Hard',
        explanation=(
            'The ohm is the SI derived unit of electrical resistance. One ohm '
            'corresponds to one volt per ampere.'
        ),
    ),
    Question(
        text='What does CPU stand for?',
        choices=[
            'Central Processing Unit',
            'Computer Personal Unit',
            'Central Program Utility',
            'Core Processing Unit',
        ],
        correct_answer='Central Processing Unit',
        category='Technology',
        difficulty='Easy',
        explanation=(
            'CPU stands for Central Processing Unit. It executes instructions '
            'and coordinates many of a computer’s operations.'
        ),
    ),
    Question(
        text='What does USB stand for?',
        choices=[
            'United System Board',
            'Universal Serial Bus',
            'Unified Software Backup',
            'Universal Storage Block',
        ],
        correct_answer='Universal Serial Bus',
        category='Technology',
        difficulty='Easy',
        explanation=(
            'USB stands for Universal Serial Bus. It is a standard for '
            'connecting peripherals and transferring data and power.'
        ),
    ),
    Question(
        text='What does the "www" in a website address stand for?',
        choices=[
            'Wide World Web',
            'World Web Wide',
            'World Wide Web',
            'Web World Wide',
        ],
        correct_answer='World Wide Web',
        category='Technology',
        difficulty='Easy',
        explanation=(
            'WWW stands for World Wide Web, the system of interlinked resources '
            'accessed over the internet using web technologies.'
        ),
    ),
    Question(
        text='What does HTML stand for?',
        choices=[
            'High Transfer Markup Language',
            'HyperText Machine Language',
            'Home Tool Markup Language',
            'HyperText Markup Language',
        ],
        correct_answer='HyperText Markup Language',
        category='Technology',
        difficulty='Medium',
        explanation=(
            'HTML stands for HyperText Markup Language. It structures content '
            'on web pages.'
        ),
    ),
    Question(
        text='How many bits are in one byte?',
        choices=[
            '4',
            '8',
            '16',
            '32',
        ],
        correct_answer='8',
        category='Technology',
        difficulty='Medium',
        explanation=(
            'A byte is conventionally eight bits. A bit is a binary digit that '
            'can represent 0 or 1.'
        ),
    ),
    Question(
        text=(
            'Which type of computer memory loses its contents when the power is '
            'turned off?'
        ),
        choices=[
            'Hard disk',
            'SSD',
            'RAM',
            'USB flash drive',
        ],
        correct_answer='RAM',
        category='Technology',
        difficulty='Medium',
        explanation=(
            'RAM is volatile memory: its contents are normally lost when the '
            'computer loses power. Storage drives retain data without power.'
        ),
    ),
    Question(
        text='Who created the Python programming language?',
        choices=[
            'Linus Torvalds',
            'Guido van Rossum',
            'James Gosling',
            'Bjarne Stroustrup',
        ],
        correct_answer='Guido van Rossum',
        category='Technology',
        difficulty='Hard',
        explanation=(
            'Guido van Rossum created Python and released its first public '
            'version in 1991.'
        ),
    ),
    Question(
        text='In networking, what does DNS stand for?',
        choices=[
            'Digital Network Service',
            'Data Naming Standard',
            'Domain Name System',
            'Dynamic Node Server',
        ],
        correct_answer='Domain Name System',
        category='Technology',
        difficulty='Hard',
        explanation=(
            'DNS stands for Domain Name System. It translates human-readable '
            'domain names into information such as IP addresses.'
        ),
    ),
    Question(
        text='What is the binary number 11010 equal to in decimal?',
        choices=[
            '22',
            '26',
            '28',
            '30',
        ],
        correct_answer='26',
        category='Technology',
        difficulty='Hard',
        explanation='Binary 11010 equals 16 + 8 + 2, which totals 26 in decimal.',
    ),
]


def build_question_pool(category: str, difficulty: str) -> list[Question]:
    """Return a new list of questions matching the chosen filters.

    Parameters
    ----------
    category : str
        Category name or "All Categories".
    difficulty : str
        Difficulty name or "All difficulties".

    Returns
    -------
    list[Question]
        Questions matching both selections.

    Raises
    ------
    ValueError
        If the category or difficulty is not a supported menu option.
    """
    valid_categories: tuple[str, ...] = (*CATEGORIES, "All Categories")
    valid_difficulties: tuple[str, ...] = (*DIFFICULTIES, "All difficulties")
    if category not in valid_categories:
        raise ValueError("Unknown category selection.")
    if difficulty not in valid_difficulties:
        raise ValueError("Unknown difficulty selection.")

    return [
        question
        for question in QUESTIONS
        if (category == "All Categories" or question.category == category)
        and (
            difficulty == "All difficulties"
            or question.difficulty == difficulty
        )
    ]
