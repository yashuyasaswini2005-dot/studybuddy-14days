
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

load_dotenv()

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL_LARGE"),
    temperature=0
)

response = llm.invoke(
    "What is Generative AI? Explain in one line."
)

print("Groq API is working!")
print(response.content)
