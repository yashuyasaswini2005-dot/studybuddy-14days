
from langchain_text_splitters import RecursiveCharacterTextSplitter


# --------------------------------
# SPLIT DOCUMENTS
# --------------------------------

def split_docs(docs, chunk_size=1000):
    """
    Split documents into smaller chunks.

    chunk_size controls the approximate maximum
    number of characters in each chunk.
    """

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=min(100, chunk_size // 5),
        separators=["\n\n", "\n", ". ", " ", ""],
        add_start_index=True
    )

    chunks = text_splitter.split_documents(docs)

    return chunks
