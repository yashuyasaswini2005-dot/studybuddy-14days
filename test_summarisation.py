
import time

from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader
)

from studybuddy.chains import (
    summarise_chain,
    map_reduce_summarise_chain
)


# --------------------------------
# LOAD WEB PAGE
# --------------------------------

print("\nLoading web page...")

web_docs = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Artificial_intelligence"
).load()

# Keep only the first 3,000 characters to reduce token usage
web_docs[0].page_content = web_docs[0].page_content[:3000]

print("Web documents:", len(web_docs))
print("Web content length:", len(web_docs[0].page_content))


# --------------------------------
# STUFF SUMMARISATION
# --------------------------------

print("\n========== STUFF SUMMARY ==========")

start_time = time.perf_counter()

web_result = summarise_chain.invoke({
    "input_documents": web_docs
})

stuff_time = time.perf_counter() - start_time

print(web_result["output_text"])
print(f"\nStuff execution time: {stuff_time:.2f} seconds")


# --------------------------------
# LOAD PDF
# --------------------------------

print("\nLoading PDF...")

pdf_docs = PyPDFLoader(
    "data/artificial_intelligence.pdf"
).load()

print("PDF documents:", len(pdf_docs))


# --------------------------------
# MAP-REDUCE SUMMARISATION
# --------------------------------

print("\n========== MAP-REDUCE SUMMARY ==========")

start_time = time.perf_counter()

pdf_result = map_reduce_summarise_chain.invoke({
    "input_documents": pdf_docs
})

map_reduce_time = time.perf_counter() - start_time

print(pdf_result["output_text"])
print(
    f"\nMap-Reduce execution time: "
    f"{map_reduce_time:.2f} seconds"
)


# --------------------------------
# COMPARISON
# --------------------------------

print("\n========== TIME COMPARISON ==========")
print(f"Stuff: {stuff_time:.2f} seconds")
print(f"Map-Reduce: {map_reduce_time:.2f} seconds")
