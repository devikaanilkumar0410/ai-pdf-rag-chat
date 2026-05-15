from pdf_reader import extract_text_from_pdf
from chunking import chunk_text

text = extract_text_from_pdf("sample.pdf")

chunks = chunk_text(text)

print("TOTAL CHUNKS:", len(chunks))

print("\nFIRST CHUNK:\n")
print(chunks[0])