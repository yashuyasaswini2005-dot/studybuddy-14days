
from studybuddy.rag import ask_notes

questions = [
    "What is Artificial Intelligence?",
    "What are the applications of AI?",
    "What is Machine Learning?",
    "What is Deep Learning?",
    "What are the advantages of AI?",
    "What is quantum teleportation?",
    "Who invented the first computer in 1800?"
]

for question in questions:
    print("\nQuestion:", question)

    result = ask_notes(question)

    print("Answer:", result["answer"])

    print("Sources:")
    for source in result["sources"]:
        print("File:", source["source"])
        print("Page:", source["page"])
