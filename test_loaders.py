
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    WebBaseLoader,
)

# 1. Load PDF
pdf_docs = PyPDFLoader(
    "data/artificial_intelligence.pdf"
).load()

# 2. Load text file
text_docs = TextLoader(
    "data/artificial_intelligence.txt",
    encoding="utf-8"
).load()

# 3. Load web page
web_docs = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Artificial_intelligence"
).load()


def show_documents(name, docs):
    print(f"\n--- {name} ---")
    print("Document count:", len(docs))

    for doc in docs:
        print("Metadata:", doc.metadata)


show_documents("PDF", pdf_docs)
show_documents("TEXT", text_docs)
show_documents("WEB", web_docs)
