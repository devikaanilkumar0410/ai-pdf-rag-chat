# from fastapi import FastAPI, UploadFile, File

# from pdf_reader import extract_text_from_pdf
# from chunking import chunk_text
# from embeddings import create_embedding
# from vector_store import collection
# from rag_pipeline import ask_pdf
# from fastapi.middleware.cors import CORSMiddleware

# app = FastAPI()
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )


# @app.get("/")
# def home():

#     return {
#         "message": "AI PDF RAG Backend Running"
#     }


# @app.post("/upload-pdf")
# async def upload_pdf(file: UploadFile = File(...)):

#     # save uploaded pdf

#     pdf_path = file.filename

#     with open(pdf_path, "wb") as f:
#         content = await file.read()
#         f.write(content)

#     # extract text

#     text = extract_text_from_pdf(pdf_path)

#     # chunk text

#     chunks = chunk_text(text)

#     # clear old database

#     collection.delete(
#         ids=collection.get()["ids"]
#     )

#     # create embeddings

#     embeddings = []

#     for chunk in chunks:

#         embedding = create_embedding(chunk)

#         embeddings.append(embedding)

#     # store in chromadb

#     ids = [str(i) for i in range(len(chunks))]

#     collection.add(
#         ids=ids,
#         documents=chunks,
#         embeddings=embeddings
#     )

#     return {
#         "message": "PDF uploaded successfully",
#         "chunks_stored": len(chunks)
#     }


# @app.get("/chat")
# def chat(question: str):

#     answer = ask_pdf(question)

#     return {
#         "question": question,
#         "answer": answer
#     }   





from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import os

from pdf_reader import extract_text_from_pdf
from chunking import chunk_text
from embeddings import create_embedding
from vector_store import collection
from rag_pipeline import ask_pdf

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create uploads folder
UPLOAD_FOLDER = "uploaded_pdfs"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.get("/")
def home():

    return {
        "message": "AI PDF RAG Backend Running"
    }


@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    # Save uploaded PDF
    pdf_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(pdf_path, "wb") as f:
        content = await file.read()
        f.write(content)

    print("PDF Saved")

    # Extract text
    print("Extracting text...")
    text = extract_text_from_pdf(pdf_path)

    # Chunk text
    print("Chunking text...")
    chunks = chunk_text(text)

    # Clear old ChromaDB data
    existing_ids = collection.get()["ids"]

    if len(existing_ids) > 0:
        collection.delete(ids=existing_ids)

    print("Old embeddings deleted")

    # Create embeddings
    embeddings = []

    print("Creating embeddings...")

    for chunk in chunks:

        embedding = create_embedding(chunk)

        embeddings.append(embedding)

    # Store in ChromaDB
    ids = [str(i) for i in range(len(chunks))]

    print("Storing in ChromaDB...")

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings
    )

    print("DONE")

    return {
        "message": "PDF uploaded and processed successfully",
        "chunks_stored": len(chunks),
        "pdf_name": file.filename
    }


@app.get("/chat")
def chat(question: str):

    answer = ask_pdf(question)

    return {
        "question": question,
        "answer": answer
    }