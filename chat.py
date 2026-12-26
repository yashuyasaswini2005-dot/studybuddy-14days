
from studybuddy.llm import get_llm
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

llm = get_llm()

SYSTEM_PROMPT = """
You are StudyBuddy, a friendly and helpful AI study assistant.

Your rules:
- Be friendly and supportive.
- Encourage the learner.
- Explain concepts in simple words.
- Help students prepare for exams.
- At the end of every explanation, ask one
  check-your-understanding question.
"""


def chat(history, user_text):

    # Add user message
    history.append(HumanMessage(content=user_text))

    # Get AI response
    response = llm.invoke(history)

    # Add AI response to history
    history.append(AIMessage(content=response.content))

    return response.content, history


# Trimming function
def trim_history(history):

    # Keep system message + last four messages
    return [history[0]] + history[1:][-4:]


def main():

    history = [SystemMessage(content=SYSTEM_PROMPT)]

    print("\n===== StudyBuddy - AFTER TRIMMING =====")
    print("Type exit to stop.")

    while True:

        user_text = input("\nYou: ")

        if user_text.lower() == "exit":
            break

        reply, history = chat(history, user_text)

        print("\nStudyBuddy:", reply)

        # Apply trimming
        history = trim_history(history)

        print("History messages:", len(history))


if __name__ == "__main__":
    main()
