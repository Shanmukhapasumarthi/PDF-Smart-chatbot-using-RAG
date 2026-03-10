===============================
RAG DOCUMENT QUESTION ANSWERING SYSTEM
===============================

1. OVERVIEW AND PROBLEM STATEMENT
---------------------------------
This project implements a Retrieval-Augmented Generation (RAG) system that allows users to ask questions from a collection of documents.

Organizations often store knowledge in multiple formats such as:
- PDF
- Text
- JSON

Searching through these documents manually is inefficient. This project solves that problem by creating an intelligent AI system that:

1. Loads documents from multiple file formats
2. Converts them into vector embeddings
3. Stores embeddings in a FAISS vector database
4. Retrieves the most relevant document chunks
5. Uses a Large Language Model (LLM) to generate answers
6. Provides a Flask-based web interface for user interaction

The system enables users to ask natural language questions and receive summarized answers from the document collection.

---------------------------------

2. MODELS USED AND THEIR ARCHITECTURE
-------------------------------------

1. Sentence Transformer (Embedding Model)

Model:
all-MiniLM-L6-v2

Architecture:
- Transformer-based encoder
- 6-layer MiniLM architecture
- Produces 384-dimensional embeddings

Workflow:

Text Chunk
     ↓
Transformer Encoder
     ↓
Mean Pooling
     ↓
Dense Vector Embedding

Purpose:
Convert document chunks into numerical vectors for semantic search.

--------------------------------------------------

2. Large Language Model (LLM)

Model:
llama-3.1-8b-instant (via Groq API)

Architecture:
- Transformer decoder architecture
- Uses attention mechanism
- Generates natural language responses

Workflow:

User Query + Retrieved Context
            ↓
          LLM
            ↓
     Generated Summary

Purpose:
Generate human-readable answers using retrieved document context.

--------------------------------------------------

3. Vector Search Model

Library:
FAISS (Facebook AI Similarity Search)

Architecture:
IndexFlatL2 vector index

Similarity Method:
Euclidean Distance (L2)

Workflow:

Query Embedding
      ↓
Vector Similarity Search
      ↓
Top-K Relevant Document Chunks

Purpose:
Efficient retrieval of relevant documents.

---------------------------------

3. TRAINING DETAILS
-------------------

This system does not require traditional training.

Instead it uses a pipeline approach:

Step 1: Document Loading
Load documents from multiple formats including:
PDF, TXT, JSON

Step 2: Document Chunking

Chunk Size: 1000 characters  
Chunk Overlap: 200 characters

Purpose:
Split large documents into smaller meaningful pieces.

Step 3: Embedding Generation

SentenceTransformer("all-MiniLM-L6-v2")

Each chunk is converted into a vector representation.

Step 4: Vector Storage

Embeddings are stored inside a FAISS index.

Step 5: Query Embedding

The user question is converted into an embedding.

Step 6: Similarity Search

Top-k relevant chunks are retrieved.

Step 7: Answer Generation

Retrieved context is sent to the LLM to generate the final answer.

---------------------------------

4. PROJECT STRUCTURE
--------------------

project/
│
├── data/
│   ├── document1.pdf
│   ├── dataset.csv
│   └── text.txt
│
├── src/
│   ├── data_loader.py
│   ├── embedding.py
│   ├── vectorstore.py
│   └── search.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── faiss_store/
│   ├── faiss.index
│   └── metadata.pkl
│
├── app.py
├── requirements.txt
├── .env
└── README.md


File Description:

data_loader.py
Loads and processes documents from multiple formats.

embedding.py
Splits documents into chunks and generates embeddings.

vectorstore.py
Builds and manages the FAISS vector database.

search.py
Handles query processing and response generation using the RAG pipeline.

app.py
Flask web application that connects the frontend with the RAG system.

---------------------------------

5. FLASK APPLICATION (app.py)
-----------------------------

The Flask application provides a simple web interface for interacting with the RAG system.

Main Features:

1. Loads documents and vector store
2. Receives user queries through an API endpoint
3. Retrieves relevant documents
4. Uses LLM to generate answers
5. Returns results as JSON

Routes:

"/"
Loads the main web interface.

"/ask"
POST endpoint that receives user questions and returns answers.

Workflow:

User Question
      ↓
Flask API
      ↓
RAG Retrieval
      ↓
LLM Generation
      ↓
Answer Returned to Frontend

---------------------------------

6. TECH STACK
-------------

Programming Language
Python

Framework
Flask

Libraries
- LangChain
- SentenceTransformers
- FAISS
- NumPy
- Python-dotenv

LLM Provider
Groq API

Embedding Model
all-MiniLM-L6-v2

Vector Database
FAISS

Frontend
HTML, CSS, JavaScript

---------------------------------

7. FUTURE IMPROVEMENTS
----------------------

1. Add authentication system for multiple users

2. Implement hybrid search
(BM25 + Dense Embeddings)

3. Add document upload feature

4. Use scalable vector databases
- Pinecone
- Weaviate

5. Add streaming LLM responses

6. Implement document reranking models

7. Deploy system using Docker or cloud platforms.

---------------------------------

8. INSTALL DEPENDENCIES
-----------------------

Install required packages:

pip install -r requirements.txt

---------------------------------

9. RUN THE PROJECT
------------------

Step 1: Add API key

Create .env file

GROQ_API_KEY=your_api_key_here

Step 2: Run Flask server

python app.py

Step 3: Open browser

http://127.0.0.1:5000

Step 4: Ask questions related to your documents.
