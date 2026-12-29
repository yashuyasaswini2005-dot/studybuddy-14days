
# Day 09 – Text Splitting and Embeddings

## 1. Document Splitting Experiment

I tested three chunk sizes using LangChain's RecursiveCharacterTextSplitter.

| Chunk size | Number of chunks | Possible sentence cuts |
|---|---:|---:|
| 300 | 15 | 7 |
| 1000 | 5 | 1 |
| 2000 | 3 | 1 |

### Observations

- Smaller chunks generated more chunks.
- Larger chunks generated fewer chunks.
- The 300-character setting had more possible sentence cuts.
- I selected 1000 characters as my starting chunk size because it provided a reasonable balance between chunk count and sentence boundaries.

Note: Sentence cuts were estimated by checking the punctuation at the end of each chunk. This is a heuristic, not a definitive sentence-boundary test.

