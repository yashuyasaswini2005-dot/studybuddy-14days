
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
llm=get_llm

# Get the language model

# Chain 1: Explain a topic
explain_prompt = PromptTemplate.from_template(
    """
    You are a patient AI study assistant.

    Explain the topic {topic} at {level} level.
    Use simple language and give an example.
    """
)

explain_chain = explain_prompt | llm | StrOutputParser()


# Chain 2: Explain and create revision points
revision_prompt = PromptTemplate.from_template(
    """
    You are an AI study assistant.

    Topic: {topic}
    Level: {level}

    Explanation:
    {explanation}

    Convert this explanation into exactly
    3 short revision points.
    """
)

study_chain = (
    RunnablePassthrough.assign(
        explanation=explain_chain
    )
    | revision_prompt
    | llm
    | StrOutputParser()
)
print("Study Buddy chain is running!")