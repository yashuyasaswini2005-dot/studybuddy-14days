
from studybuddy.kb import get_retriever

question = "What is Artificial Intelligence?"

for search_type in ["similarity", "mmr"]:
    print("\n" + "=" * 60)
    print("SEARCH TYPE:", search_type.upper())

    retriever = get_retriever(k=2, search_type=search_type)
    results = retriever.invoke(question)

    for i, doc in enumerate(results, 1):
        print(f"\nResult {i}")
        print("Page:", doc.metadata.get("page", 0) + 1)
        print("Content:", doc.page_content[:250])
