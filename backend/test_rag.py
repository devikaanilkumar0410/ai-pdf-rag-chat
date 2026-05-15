from rag_pipeline import ask_pdf

question = "What is supervised learning?"

response = ask_pdf(question)

print("\nANSWER:\n")

print(response)