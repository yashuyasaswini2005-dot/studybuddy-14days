
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

question = "Explain an LLM using a cricket example."

for temp in [0, 1]:
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temp,
        max_tokens=200
    )

    reply = llm.invoke([
        ("system", "You are a friendly cricket commentator."),
        ("human", question)
    ])

    print("\nTemperature:", temp)
    print(reply.content)
