
from pydantic import BaseModel, Field, field_validator


class Flashcard(BaseModel):
    question: str
    answer: str


class FlashcardSet(BaseModel):
    topic: str
    flashcards: list[Flashcard] = Field(
        min_length=5,
        max_length=5
    )


class QuizQuestion(BaseModel):
    question: str
    options: list[str] = Field(
        min_length=4,
        max_length=4
    )
    correct_index: int = Field(ge=0, le=3)


if __name__ == "__main__":
    quiz = QuizQuestion(
        question="What is Python?",
        options=[
            "Programming language",
            "Database",
            "Browser",
            "Operating System"
        ],
        correct_index=0
    )

    print(quiz)
