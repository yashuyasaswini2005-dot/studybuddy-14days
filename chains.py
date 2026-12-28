
from studybuddy.llm import get_llm
from studybuddy.schemas import (
    FlashcardSet,
    QuizSet
)

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.chains.summarize import load_summarize_chain


# Initialize model
model = get_llm()
parser = StrOutputParser()


# STUDY EXPLANATION
study_prompt = ChatPromptTemplate.from_template(
    """
    Explain {topic} for a {level} student.
    Use simple English with examples.
    """
)

study_chain = study_prompt | model | parser


# FLASHCARDS
flashcard_prompt = ChatPromptTemplate.from_template(
    """
    Create exactly five useful flashcards from these notes.

    NOTES:
    {topic}

    Each flashcard must contain:
    - front: A clear question.
    - back: A simple and correct answer.

    Return only structured FlashcardSet data.
    """
)

flashcard_model = model.with_structured_output(FlashcardSet)

flashcard_chain = flashcard_prompt | flashcard_model


def make_flashcards(topic):
    return flashcard_chain.invoke({"topic": topic})


# QUIZ: 10 QUESTIONS
quiz_prompt = ChatPromptTemplate.from_template(
    """
    Create exactly 10 multiple-choice questions using these notes.

    NOTES:
    {topic}

    Requirements:
    1. Every question must have exactly four options.
    2. Only one option must be correct.
    3. correct_index must be between 0 and 3.
    4. Give a short explanation for every answer.
    5. Do not repeat questions.

    Return only structured QuizSet data.
    """
)

quiz_model = model.with_structured_output(QuizSet)

quiz_chain = quiz_prompt | quiz_model


def make_quiz(topic):
    return quiz_chain.invoke({"topic": topic})


# DOCUMENT SUMMARIZATION
summarise_chain = load_summarize_chain(
    model,
    chain_type="stuff"
)

map_reduce_summarise_chain = load_summarize_chain(
    model,
    chain_type="map_reduce"
)
