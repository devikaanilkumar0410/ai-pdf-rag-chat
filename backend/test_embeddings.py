from embeddings import create_embedding

embedding = create_embedding(
    "Deep learning is powerful"
)

print("VECTOR LENGTH:")
print(len(embedding))

print("\nFIRST 10 VALUES:")
print(embedding[:10])