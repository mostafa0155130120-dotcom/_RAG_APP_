
# PDF Question Answering System (RAG)

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions about their content.

The system retrieves relevant text chunks from the uploaded document using semantic search and generates context-aware answers using Google's Gemini API.

## Architecture

1. **PDF Ingestion:** Extract text from uploaded PDF files.
2. **Text Chunking:** Split extracted text into overlapping chunks.
3. **Embedding Generation:** Convert text chunks into vector representations using `all-MiniLM-L6-v2`.
4. **Vector Storage:** Store embeddings and document chunks in ChromaDB.
5. **Retrieval:** Retrieve the most relevant chunks based on the user's question.
6. **Answer Generation:** Pass the retrieved context and question to Gemini to generate an answer.

## Features

- PDF document upload.
- PDF text extraction.
- Overlapping text chunking.
- Local semantic embeddings.
- Persistent vector storage using ChromaDB.
- Similarity-based document retrieval.
- Context-aware question answering using Gemini.
- FastAPI REST API.

## Tech Stack

- Python
- FastAPI
- Sentence Transformers
- ChromaDB
- Google Gemini API
- PyPDF
- Pydantic

## Project Structure

```text
RAG_App/
│
├── api/
│   ├── main.py
│   └── schemes.py
│
├── Modules/
│   ├── embedding.py
│   ├── llm.py
│   ├── pdf_utils.py
│   └── vectordb.py
│
├── Prompts/
│   └── prompt.txt
│
├── chroma_db/          # Generated locally
├── notebook.ipynb
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/mostafa0155130120-dotcom/_RAG_APP_.git
cd _RAG_APP_
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Linux / macOS:**
```bash
source .venv/bin/activate
```

**Windows:**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

## Running the Application

Start the FastAPI server:

```bash
uvicorn api.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### 1. Home

```http
GET /
```

Checks whether the API is running.

### 2. Upload PDF

```http
POST /upload
```

Upload a PDF document to extract, chunk, embed, and store its content.

**Request:** Multipart form-data with a `file` field containing a PDF.

### 3. Ask a Question

```http
POST /ask
```

Ask a question about the uploaded document.

**Request Body:**

```json
{
    "question": "What is this document about?"
}
```

**Response:**

```json
{
    "question": "What is this document about?",
    "answer": "Generated answer based on the document context."
}
```

## Important Notes

- Embeddings are generated locally using Sentence Transformers.
- Gemini API is used for answer generation.
- ChromaDB stores vectors persistently in the local `chroma_db/` directory.
- The current implementation uses a single shared collection. Uploading a new PDF replaces the previously indexed document.
- The application currently provides a basic single-document RAG workflow.

## Future Improvements

- Support multiple PDF documents.
- Add document-level metadata and filtering.
- Improve chunking strategies.
- Add retrieval evaluation.
- Implement source citations in generated answers.
- Add conversation history.
