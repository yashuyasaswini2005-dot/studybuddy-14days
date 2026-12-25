
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizQuestion


# --------------------------------
# 1. Generate 5 Flashcards
# --------------------------------

def make_flashcards(topic: str):

    llm = get_llm()

    parser = PydanticOutputParser(
        pydantic_object=FlashcardSet
    )

    prompt = PromptTemplate(
        template="""
You are an expert teacher.

Create exactly 5 flashcards about {topic}.

Each flashcard must contain:
- A clear question
- A simple and correct answer

Return the result in the required format.

{format_instructions}
""",
        input_variables=["topic"],
        partial_variables={
            "format_instructions": parser.get_format_instructions()
        }
    )

    chain = prompt | llm | parser

    result = chain.invoke({"topic": topic})

    return result


# --------------------------------
# 2. Generate 3 Quiz Questions
# --------------------------------


def make_quiz(topic: str):
    llm = get_llm()
    parser = PydanticOutputParser(pydantic_object=QuizQuestion)

    prompt = PromptTemplate(
        template="""
You are an expert quiz creator.

Generate ONE multiple-choice question about {topic}.

IMPORTANT RULES:
- Generate a question about a DIFFERENT concept each time.
- Do not repeat or rephrase any previous question.
- Explore a new topic, concept, or Python feature.
- Provide exactly 4 options.
- Only one option must be correct.
- correct_index must be between 0 and 3.
- correct_index must identify the correct option.

Previously generated questions:
{previous_questions}

{format_instructions}
""",
        input_variables=["topic", "previous_questions"],
        partial_variables={
            "format_instructions": parser.get_format_instructions()
        }
    )

    chain = prompt | llm | parser

    questions = []

    for i in range(3):
        previous_questions = "\n".join(
            q.question for q in questions
        ) or "None"

        # Retry if the model repeats an exact question
        for attempt in range(5):
            question = chain.invoke({
                "topic": topic,
                "previous_questions": previous_questions
            })

            if all(
                question.question.strip().lower()
                != existing.question.strip().lower()
                for existing in questions
            ):
                break
        else:
            raise ValueError(
                "Could not generate 3 unique questions. Please try again."
            )

        questions.append(question)

    return questions
