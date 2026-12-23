
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
import os

load_dotenv()

prompts = [
    "What is generative AI? Explain in simple English with one example.",
    "What is the difference between AI, ML and Deep Learning? Explain in simple words.",
    "Write a Python program to check whether a number is prime. Explain the code."
]

models = {
    "Large Groq": ChatGroq(
        model=os.getenv("GROQ_MODEL_LARGE"),
        temperature=0
    ),
    "Small Groq": ChatGroq(
        model=os.getenv("GROQ_MODEL_SMALL"),
        temperature=0
    ),
    "Local Ollama": ChatOllama(
        model=os.getenv("OLLAMA_MODEL"),
        temperature=0
    )
}

for name, model in models.items():
    print("\n==========", name, "==========")

    for i, prompt in enumerate(prompts, 1):
        try:
            start = time.time()
            response = model.invoke(prompt)
            elapsed = time.time() - start

            print(f"\nPrompt {i}")
            print("Time:", round(elapsed, 2), "seconds")
            print("Answer:", response.content)

        except Exception as e:
            print(f"\n{name} failed:", e)
