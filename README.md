# RAG Project using LangChain and MongoDB

This project implements a Retrieval-Augmented Generation (RAG) system using:

### Technologies Used
- Python
- LangChain
- OpenAI API
- OpenAI Embeddings (`text-embedding-3-small`)
- MongoDB Atlas
- PyMongo

### Project Workflow
1. Load text documents using TextLoader.
2. Split documents into smaller chunks.
3. Generate embeddings using OpenAI.
4. Store text and embeddings in MongoDB Atlas.
5. Retrieve relevant documents using similarity search.
6. Generate answers using OpenAI GPT-4.1-mini based on retrieved context.

### Files
- `ingestion.py` – Document loading, splitting and storing embeddings.
- `retrieval.py` – Similarity search and answer generation.
- `example.txt` – Sample text document.
