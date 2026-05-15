# import ollama

# from retrieve import retrieve

# LLM_MODEL = "phi3"

# def ask_pdf(question):

#     retrieved_chunks = retrieve(question)

#     context = "\n".join(retrieved_chunks)

#     prompt = f"""
#     You are a helpful AI assistant.

#     Answer ONLY from the provided context.

#     If the answer is not in the context,
#     say:
#     "I could not find the answer in the PDF."

#     Context:
#     {context}

#     Question:
#     {question}
#     """

#     response = ollama.chat(
#         model=LLM_MODEL,
#         messages=[
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ]
#     )

#     return response["message"]["content"]





import ollama

from retrieve import retrieve

LLM_MODEL = "phi3"

def ask_pdf(question):

    retrieved_chunks = retrieve(question, top_k=5)

    context = "\n".join(retrieved_chunks)

    prompt = f"""
You are a helpful AI assistant.

Answer the user's question ONLY using the provided context.

If the answer is not available in the context,
say:
"I could not find the answer in the PDF."

Context:
{context}

User Question:
{question}

Answer:
"""

    response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"].strip()