# ==========================================
# File: quiz.py
# Description:
# Handles quiz gameplay and scoring.
# ==========================================

import random


class Quiz:

    def __init__(self, player_name, category, questions):
        """
        Initialize a new quiz.
        """

        self.player_name = player_name
        self.category = category

        # Copy the list so original data isn't modified
        self.questions = questions[:]

        self.score = 0
        self.correct_answers = 0
        self.wrong_answers = 0

        # Store incorrect questions
        self.incorrect_questions = []

        # Randomize question order
        random.shuffle(self.questions)

    # -------------------------------------
    # Start Quiz
    # -------------------------------------

    def start(self):

        print("\n" + "=" * 60)
        print(f"Player   : {self.player_name}")
        print(f"Category : {self.category}")
        print("=" * 60)

        question_number = 1

        for question in self.questions:

            print(f"\nQuestion {question_number}/{len(self.questions)}")

            question.display()

            user_answer = self.get_answer()

            if question.check_answer(user_answer):

                print("Correct!\n")

                self.score += 1
                self.correct_answers += 1

            else:

                print("Wrong!")

                print(
                    f"Correct Answer: {question.get_correct_option()}"
                )

                question.show_explanation()

                self.wrong_answers += 1

                self.incorrect_questions.append(question)

            question_number += 1

        self.show_result()

    # -------------------------------------
    # Validate User Input
    # -------------------------------------

    def get_answer(self):

        while True:

            answer = input("\nEnter your answer (A/B/C/D): ")

            answer = answer.strip().upper()

            if answer in ["A", "B", "C", "D"]:
                return answer

            print("Invalid choice! Enter only A, B, C or D.")

    # -------------------------------------
    # Calculate Percentage
    # -------------------------------------

    def calculate_percentage(self):

        return (self.score / len(self.questions)) * 100

    # -------------------------------------
    # Grade Calculation
    # -------------------------------------

    def calculate_grade(self):

        percentage = self.calculate_percentage()

        if percentage >= 90:
            return "A+"

        elif percentage >= 80:
            return "A"

        elif percentage >= 70:
            return "B"

        elif percentage >= 60:
            return "C"

        elif percentage >= 50:
            return "D"

        return "F"

    # -------------------------------------
    # Display Final Result
    # -------------------------------------

    def show_result(self):

        percentage = self.calculate_percentage()

        grade = self.calculate_grade()

        print("\n")
        print("=" * 60)
        print("              QUIZ RESULT")
        print("=" * 60)

        print(f"Player Name      : {self.player_name}")
        print(f"Category         : {self.category}")

        print(f"Total Questions  : {len(self.questions)}")

        print(f"Correct Answers  : {self.correct_answers}")

        print(f"Wrong Answers    : {self.wrong_answers}")

        print(f"Final Score      : {self.score}")

        print(f"Percentage       : {percentage:.2f}%")

        print(f"Grade            : {grade}")

        print("=" * 60)

        self.review_wrong_answers()

    # -------------------------------------
    # Review Wrong Questions
    # -------------------------------------

    def review_wrong_answers(self):

        if len(self.incorrect_questions) == 0:

            print("\nExcellent!")
            print("You answered every question correctly.")

            return

        print("\nReview Incorrect Questions")

        print("-" * 60)

        for index, question in enumerate(self.incorrect_questions, start=1):

            print(f"\n{index}. {question.question}")

            print(
                f"Correct Answer : {question.get_correct_option()}"
            )

            question.show_explanation()