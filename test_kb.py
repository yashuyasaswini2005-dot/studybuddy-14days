
from studybuddy.load_docs import load_and_split_documents
from studybuddy.kb import build_index

chunks = load_and_split_documents()

vector_store = build_index(chunks)

print("Total documents in database:",
      vector_store._collection.count())
