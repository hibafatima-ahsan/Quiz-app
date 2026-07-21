# ==========================================
# Quiz App
# File: main.py
# Description:
# Entry point of the Quiz Application
# ==========================================

from quiz import Quiz
from quiz_data import quiz_sections


def display_welcome():
    """Display welcome banner."""
    print("=" * 55)
    print("           WELCOME TO THE QUIZ APP")
    print("=" * 55)
    print("Test your Computer Science knowledge!")
    print()


def get_player_name():
    """Ask the player for their name."""
    while True:
        name = input("Enter your name: ").strip()

        if name:
            return name

        print("Name cannot be empty.\n")


def display_menu():
    """Display all quiz categories."""

    print("\nChoose a Quiz Category")
    print("-" * 40)

    categories = list(quiz_sections.keys())

    for index, category in enumerate(categories, start=1):
        print(f"{index}. {category}")

    print("0. Exit")

    return categories


def get_user_choice(categories):
    """Take validated menu input."""

    while True:
        try:
            choice = int(input("\nEnter your choice: "))

            if 0 <= choice <= len(categories):
                return choice

            print("Invalid option. Try again.")

        except ValueError:
            print("Please enter numbers only.")


def play_quiz(player_name):

    while True:

        categories = display_menu()

        choice = get_user_choice(categories)

        if choice == 0:
            print("\nThank you for playing!")
            print("Goodbye,", player_name)
            break

        selected_category = categories[choice - 1]

        quiz_questions = quiz_sections[selected_category]

        quiz = Quiz(
            player_name=player_name,
            category=selected_category,
            questions=quiz_questions
        )

        quiz.start()

        print("\n" + "=" * 50)

        again = input("Do you want to play another quiz? (Y/N): ").strip().lower()

        if again != "y":
            print("\nThank you for playing!")
            print("Final Goodbye,", player_name)
            break


def main():
    """Main function."""

    display_welcome()

    player_name = get_player_name()

    play_quiz(player_name)


if __name__ == "__main__":
    main()