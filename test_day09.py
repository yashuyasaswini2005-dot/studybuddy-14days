
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs


# Load the PDF and TXT documents
documents = load_all("data")

print("\nTotal original documents:", len(documents))


# Test the three chunk sizes
chunk_sizes = [300, 1000, 2000]

for size in chunk_sizes:

    chunks = split_docs(documents, chunk_size=size)

    print("\n" + "=" * 50)
    print("CHUNK SIZE:", size)
    print("NUMBER OF CHUNKS:", len(chunks))
    print("=" * 50)

    possible_cuts = 0

    for number, chunk in enumerate(chunks, start=1):

        content = chunk.page_content.strip()

        # Check whether the chunk ends with sentence punctuation
        ends_with_punctuation = content.endswith(
            (".", "!", "?", '"', "'", ")", "]")
        )

        if not ends_with_punctuation:
            possible_cuts += 1

        print(f"\nChunk {number}:")
        print(content[:250].replace("\n", " "))

        if not ends_with_punctuation:
            print("Possible sentence cut at the end.")

    print("\nPossible sentence cuts:", possible_cuts)
