# Embedding Dimensions Explanation

## What are Embeddings?

Embeddings are numerical vector representations of text.  
They convert words, sentences, or documents into numbers so that machines can understand and compare meaning.

Example:
"Artificial Intelligence" → [0.23, -0.11, 0.45, ...]

Each number in the vector represents a dimension.

---

## What is Embedding Dimension?

Embedding dimension is the number of values in the vector representation.

Example:

[0.12, 0.45, -0.33]

This vector has **3 dimensions**.

In this project we use the model:

all-MiniLM-L6-v2

Embedding dimension = **384**

---

## Why Embedding Dimensions are Important

Embedding dimensions determine how much semantic information can be captured.

Higher dimensions:
- Capture more meaning
- Improve similarity search
- Better understanding of complex text

Lower dimensions:
- Faster computation
- Less memory usage

---

## Pros of Larger Embeddings

- Better semantic understanding
- Higher search accuracy
- Captures complex relationships

---

## Cons of Larger Embeddings

- Requires more memory
- Slower search
- Larger storage size

---

## Why We Used 384 Dimensions

The model **all-MiniLM-L6-v2** provides 384 dimensional embeddings which offer a good balance between:

- performance
- accuracy
- memory usage

This makes it suitable for semantic search and RAG systems.