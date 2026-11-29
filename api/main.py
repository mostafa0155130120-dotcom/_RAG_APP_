from fastapi import FastAPI, UploadFile, File, HTTPException
from pypdf import errors

from Modules.pdf_utils import chunk_text, extract_text_from_pdf
from Modules.vectordb import build_vectordb, retrieve, get_collection
from Modules.llm import ask_gemini
from api.schemes import QuestionRequest


app = FastAPI(title="RAG Application API")

collection = get_collection()


@app.get("/")
def home():
    return {
        "message": "RAG API is running successfully."
    }


@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    global collection

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    try:
        text = extract_text_from_pdf(file.file)
        chunks = chunk_text(text)

        collection = build_vectordb(chunks)

        return {
            "message": "PDF uploaded and processed successfully.",
            "chunks_count": len(chunks)
        }

    except (ValueError, errors.PdfReadError) as e:
        raise HTTPException(status_code=400, detail=str(e))

    finally:
        file.file.close()



@app.post("/ask")
def ask_question(data: QuestionRequest):
    if collection.count() == 0:
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file first."
        )

    context = retrieve(data.question, collection)

    try:
        answer = ask_gemini(data.question, context)
    except ValueError as e:
        raise HTTPException(status_code=503, detail=str(e))

    return {
        "question": data.question,
        "answer": answer
    }
