
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.kb import get_retriever

load_dotenv()

# Get relevant information from ChromaDB
retriever = get_retriever(k=4)

# Initialize the LLM
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# RAG prompt
prompt = ChatPromptTemplate.from_template("""
You are StudyBuddy, an AI study assistant.

Answer the question using ONLY the provided context.

If the answer is not available in the context, reply exactly:
I don't know.

Always mention the source filename and page number
when answering.

Context:
{context}

Question:
{question}

Answer:
""")

# Build the RAG chain
rag_chain = prompt | model | StrOutputParser()


def ask_notes(question):
    # Retrieve relevant documents
    documents = retriever.invoke(question)

    # Prepare context
    context_parts = []

    for doc in documents:
        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page", "Unknown")

        if isinstance(page, int):
            page = page + 1

        context_parts.append(
            f"Source: {os.path.basename(str(source))}\n"
            f"Page: {page}\n"
            f"Content: {doc.page_content}"
        )

    context = "\n\n".join(context_parts)

    # Generate answer
    answer = rag_chain.invoke({
        "context": context,
        "question": question
    })

    # Return answer and sources
    unique_sources = {}

    for doc in documents:
        source = os.path.basename(
            str(doc.metadata.get("source", "Unknown"))
        )

        page = doc.metadata.get("page", "Unknown")

        if isinstance(page, int):
            page += 1

        key = (source, page)

        if key not in unique_sources:
            unique_sources[key] = {
                "source": source,
                "page": page,
                "content": doc.page_content
            }

    sources = list(unique_sources.values())

    return {
        "answer": answer,
        "sources": sources
    }
