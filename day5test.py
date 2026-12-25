
from studybuddy.chains import make_flashcards, make_quiz


def main():

    topic = input("Enter your topic: ")

    # Generate Flashcards
    print("\nGenerating 5 Flashcards...\n")

    flashcard_set = make_flashcards(topic)

    for i, card in enumerate(flashcard_set.flashcards, 1):
        print(f"\nFlashcard {i}")
        print("Question:", card.question)
        print("Answer:", card.answer)

    # Generate Quiz
    print("\nGenerating 3 Quiz Questions...\n")

    questions = make_quiz(topic)

    score = 0

    for i, question in enumerate(questions, 1):

        print(f"\nQuestion {i}: {question.question}")

        for j, option in enumerate(question.options):
            print(f"{j}. {option}")

        answer = input("Enter your answer (0-3): ")

        if not answer.isdigit() or int(answer) not in range(4):
            print("Invalid option!")
            continue

        if int(answer) == question.correct_index:
            print("Correct answer!")
            score += 1
        else:
            print("Wrong answer!")
            print(
                "Correct answer:",
                question.options[question.correct_index]
            )

    print("\n========== QUIZ RESULT ==========")
    print(f"Your final score: {score}/3")
    print("================================")


if __name__ == "__main__":
    main()
