
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)


def load_all(folder="data"):
    documents = []
    folder_path = Path(folder)

    if not folder_path.exists():
        return documents

    for pdf_file in folder_path.rglob("*.pdf"):
        loader = PyPDFLoader(str(pdf_file))
        documents.extend(loader.load())

    for txt_file in folder_path.rglob("*.txt"):
        loader = TextLoader(
            str(txt_file),
            encoding="utf-8"
        )
        documents.extend(loader.load())

    return documents
