 # ==========================================
# File: question.py
# Description:
# Stores a single quiz question.
# ==========================================


class Question:
    """
    Represents one quiz question.

    Attributes:
        question (str): Question text
        options (list): List of 4 options
        answer (str): Correct option (A, B, C, or D)
        explanation (str): Explanation shown after answering
    """

    def __init__(self, question, options, answer, explanation=""):
        self.question = question
        self.options = options
        self.answer = answer.upper()
        self.explanation = explanation

    def display(self):
        """
        Display the question and its options.
        """

        print("\n" + "=" * 60)
        print(self.question)
        print("-" * 60)

        letters = ["A", "B", "C", "D"]

        for letter, option in zip(letters, self.options):
            print(f"{letter}. {option}")

    def check_answer(self, user_answer):
        """
        Check if the user's answer is correct.

        Returns:
            True if correct, otherwise False.
        """

        return user_answer.strip().upper() == self.answer

    def show_explanation(self):
        """
        Display explanation after answering.
        """

        if self.explanation:
            print("Explanation:", self.explanation)

    def get_correct_option(self):
        """
        Return the correct option letter.
        """

        return self.answer

    def __str__(self):
        """
        String representation of the object.
        """

        return self.question

    def __repr__(self):
        """
        Representation used while debugging.
        """

        return f"Question('{self.question}')"