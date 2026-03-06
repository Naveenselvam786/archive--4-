# RAG Semantic Search Project

## Overview
This project implements a simple Retrieval-Augmented Generation (RAG) style semantic search system using FAISS and sentence embeddings.

## Technologies Used
- Python
- Sentence Transformers
- FAISS
- Pandas

## How It Works

1. Load dataset containing questions and answers
2. Convert text into embeddings
3. Store embeddings in FAISS vector database
4. Convert user query into embedding
5. Perform similarity search
6. Return the most relevant result

## Embedding Model

Model Used: all-MiniLM-L6-v2

Embedding Dimension: 384

## Problems Faced

- Understanding vector embeddings
- Handling FAISS indexing
- Managing dataset preprocessing

## Decisions Taken

- Used MiniLM model for efficient embeddings
- Used FAISS IndexFlatL2 for similarity search