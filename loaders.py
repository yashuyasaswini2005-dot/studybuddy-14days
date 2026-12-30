
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
)


def load_all(folder):
    """Load every PDF and text file from a folder."""
    folder = Path(folder)
    documents = []

    for file_path in folder.iterdir():
        if not file_path.is_file():
            continue

        suffix = file_path.suffix.lower()

        if suffix == ".pdf":
            loader = PyPDFLoader(str(file_path))
        elif suffix == ".txt":
            loader = TextLoader(
                str(file_path),
                encoding="utf-8"
            )
        else:
            continue

        loaded_docs = loader.load()
        documents.extend(loaded_docs)

        print(f"\nFile: {file_path.name}")
        print(f"Documents loaded: {len(loaded_docs)}")

        for doc in loaded_docs:
            print("Metadata:", doc.metadata)

    return documents
 