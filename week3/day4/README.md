# Vector Database 

## 1. What is a vector database?

A vector database stores data as **vectors** (lists of numbers that represent meaning) and finds the items closest in meaning to a query.

An **embedding model** creates these vectors. Similar content gets vectors that are close together.

| Text | Vector (made-up numbers) |
|---|---|
| "I love dogs" | [0.90, 0.80, 0.10] |
| "Puppies are great" | [0.88, 0.82, 0.12] |
| "Car engine repair" | [0.10, 0.05, 0.95] |

## 2. Normal database vs vector database

| Point | Normal database (MySQL, PostgreSQL) | Vector database (Qdrant) |
|---|---|---|
| Stores | Rows and columns | Vectors with text and details |
| Search type | Exact values, ranges, keywords | Similarity of meaning |
| Result | Matching rows | Closest items, ranked by score |
| Typical index | B-tree | HNSW graph |
| Used for | Banking, orders, records | Semantic search, recommendations, RAG |

Example: searching "puncture repair" can find "How to fix a flat tyre", even though the words differ.

Some normal databases can also do vector search, for example PostgreSQL with pgvector.

## 3. Why do we need a vector database?

A Python list or array works for small experiments, but has limits:

- **Persistence:** data in memory is lost when the program stops.
- **Speed:** comparing the query with every vector gets slow as data grows.
- **Concurrency:** many users reading and writing at once must be handled safely.
- **Filtering:** we often need conditions such as "search only in HR documents".
- **Updates:** documents get added, changed and deleted.

## 4. Inside Qdrant

### Collection
A group of points, similar to a table. It defines the vector size and distance metric.

### Point
One record in a collection. It has three parts:

```json
{
  "id": 1,
  "vector": [0.12, -0.45, 0.78],
  "payload": {
    "text": "Students get 15 days of leave",
    "source": "handbook.pdf",
    "page": 4
  }
}
```

- **ID:** an unsigned integer or a UUID.
- **Vector:** used for similarity search. It is shortened here; real ones have hundreds or thousands of numbers.
- **Payload:** text and metadata, used for reading and filtering.

### Why do we need the payload with the vector?

The vector is for **finding**. The payload is for **using** what was found.

- **Get the original text:** you can't reliably turn a vector back into its sentence. In RAG, the LLM is usually given the text, not the numbers.
- **Filter results:** for example, search only where `source` is `handbook.pdf`.
- **Show the source:** file name and page let the user check the answer.
- **Manage data:** find and update or delete all chunks of one document.
- **Control access:** filter by user or department. Your application must apply this filter on every search.

Without a payload, a search returns mainly IDs and scores, and you would have to look up the text in another database. That is also a valid design when the data already lives elsewhere.

### Distance metric
Decides how closeness is measured.

| Metric | Compares | Better match |
|---|---|---|
| Cosine | Direction of vectors | Higher score |
| Dot product | Direction and length | Higher score |
| Euclidean | Straight-line distance | Smaller distance |
| Manhattan | Sum of differences | Smaller distance |

### HNSW index
HNSW (Hierarchical Navigable Small World) is a graph with several layers. Search starts in the top layer, which has few points and long jumps, then moves down to more detailed layers. This avoids checking every vector. The result is approximate, so it can occasionally miss a true nearest item.

### Payload index
An index on a payload field (such as `source`) that makes filtering efficient.

### Storage
- **Write-ahead log (WAL):** changes are logged first, so they can be recovered after a crash.
- **Segments:** a collection's data is divided into parts, which are optimised in the background.
- **Quantization (optional):** compresses vectors to save memory, with some possible loss of accuracy.

## 5. How RAG works with a vector database

RAG (Retrieval-Augmented Generation) means finding relevant information first, then letting the LLM answer using it.

### Stage A: Indexing (done beforehand, repeated when documents change)

```mermaid
flowchart LR
    A[Documents] --> B[Extract text]
    B --> C[Split into chunks]
    C --> D[Embedding model]
    D --> E[(Vector DB)]
```

### Stage B: Answering (done for every question)

```mermaid
flowchart LR
    Q[Question] --> M[Same embedding model]
    M --> S[(Vector DB search)]
    S --> K[Top-K chunks]
    K --> P[Prompt: question + chunks]
    Q --> P
    P --> L[LLM]
    L --> R[Answer]
```

### Things that affect quality
- **Chunk size:** too large adds noise, too small loses context.
- **Embedding model:** use the same one for documents and questions.
- **Top-K:** too few may miss information, too many adds irrelevant text.
- **Prompt:** tell the LLM to say it does not know if the chunks lack the answer.

RAG reduces wrong answers but does not remove them.

## 6. Quick revision

- **Embedding:** meaning written as numbers.
- **Point:** ID + vector + payload.
- **Collection:** a group of points.
- **HNSW:** fast approximate search.
- **RAG:** retrieve, then generate.