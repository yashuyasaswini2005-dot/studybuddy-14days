
# Day 10: Document Retrieval with ChromaDB

<!-- Objective: Build a persistent document retrieval system -->

## 1. Objective

Learn how to load PDF documents, split them into chunks, generate embeddings, and store them in a persistent Chroma vector database.

## 2. Tools and Technologies

- Python
- LangChain
- ChromaDB
- Hugging Face Embeddings
- PyPDFLoader
- RecursiveCharacterTextSplitter
- VS Code

## 3. Project Structure

```text
studdybuddy/
│
├── data/
│   └── artificial_intelligence.pdf
│
├── studybuddy/
│   ├── load_docs.py
│   ├── kb.py
│   └── test_search.py
│
├── chroma_db/
├── daily/
│   └── day10.md
└── .gitignore
```

## 4. Document Loading and Chunking

<!-- Load the PDF and divide it into smaller text chunks -->

PDF File: `artificial_intelligence.pdf`

- Total chunks created: 8
- Chunk size: 500
- Chunk overlap: 100

Each chunk retains its source filename and page number as metadata.

## 5. Vector Database

<!-- Store document embeddings in ChromaDB -->

Used the Hugging Face embedding model:

`sentence-transformers/all-MiniLM-L6-v2`

Created a persistent Chroma database using:

`chroma_db/`

Implemented two important functions:

- `build_index(chunks)` – Creates the vector index and prevents duplicate insertion.
- `get_retriever(k, search_type)` – Retrieves relevant document chunks.

## 6. Questions Tested

<!-- Test semantic retrieval using five questions -->

1. What is Artificial Intelligence?
2. What are the different types of AI?
3. What is Machine Learning?
4. What is Deep Learning?
5. What is Natural Language Processing?

Verified retrieved passages using source filenames and page numbers.

## 7. Retrieval Comparison

### A. k=2 vs k=6

| Method | Description |
|---|---|
| k=2 | Retrieves 2 relevant chunks |
| k=6 | Retrieves 6 relevant chunks |

Increasing k provides more context but may also retrieve less relevant passages.

### B. Similarity Search vs MMR

| Similarity Search | MMR |
|---|---|
| Finds chunks most similar to the query | Balances relevance and diversity |
| May return similar passages | Reduces repetitive results |
| Focuses on similarity | Focuses on similarity and diversity |

### Observation

Similarity Search retrieved the AI introduction and conclusion.

MMR retrieved the AI introduction and a separate passage about AI applications.

## 8. Learning Outcomes

- Learned PDF loading and text splitting.
- Understood text embeddings.
- Created a persistent Chroma vector database.
- Implemented semantic search.
- Compared k values and retrieval strategies.
- Understood the importance of source metadata.

## 9. Conclusion

Successfully built a document retrieval system using LangChain, Hugging Face Embeddings, and ChromaDB.

This task helped me understand how documents can be converted into searchable knowledge for AI applications.

<!-- End of Day 10 Challenge -->
