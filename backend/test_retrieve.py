from retrieve import retrieve

query = "What is deep learning?"

results = retrieve(query)

print("\nRETRIEVED CHUNKS:\n")

for i, chunk in enumerate(results):

    print(f"\nCHUNK {i+1}:\n")

    print(chunk)