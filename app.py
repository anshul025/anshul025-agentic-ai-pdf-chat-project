from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi import FastAPI, UploadFile, File
from tools.pdf_tool import read_pdf
from tools.memory_tool import split_text
from memory.vector_store import create_vector_store
from agents.qa_agent import answer_question
import shutil
import os

app = FastAPI(title="Agentic AI PDF QA System")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def home():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()


VECTOR_STORE = None

@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    global VECTOR_STORE

    os.makedirs("data", exist_ok=True)
    file_path = f"data/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = read_pdf(file_path)
    chunks = split_text(text)
    VECTOR_STORE = create_vector_store(chunks)

    return {"message": "PDF uploaded and processed successfully."}

@app.post("/ask/")
async def ask_question(question: str):
    if VECTOR_STORE is None:
        return {"error": "Please upload a PDF first."}

    # answer = answer_question(VECTOR_STORE, question)
    # return {"answer": answer}

    result = answer_question(VECTOR_STORE, question)
    return {
        "answer": result["answer"],
        "confidence": f'{result["confidence"]}%'
    }