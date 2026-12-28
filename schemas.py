
from pydantic import BaseModel, Field
from typing import List


class Flashcard(BaseModel):
    front: str
    back: str


class FlashcardSet(BaseModel):
    flashcards: List[Flashcard]


class QuizQuestion(BaseModel):
    question: str
    options: List[str] = Field(
        description="Exactly four answer options"
    )
    correct_index: int = Field(
        ge=0,
        le=3,
        description="Correct option index from 0 to 3"
    )
    explanation: str


class QuizSet(BaseModel):
    questions: List[QuizQuestion] = Field(
        description="Exactly ten multiple-choice questions"
    )
