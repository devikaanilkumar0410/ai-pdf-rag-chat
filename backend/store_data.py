from pdf_reader import extract_text_from_pdf
from chunking import chunk_text
from embeddings import create_embedding
from vector_store import store_chunks

print("Reading PDF...")

text = extract_text_from_pdf("sample.pdf")

print("Chunking text...")

chunks = chunk_text(text)

print("Creating embeddings...")

embeddings = []

for chunk in chunks:

    embedding = create_embedding(chunk)

    embeddings.append(embedding)

print("Storing in ChromaDB...")

store_chunks(chunks, embeddings)

print("DONE")