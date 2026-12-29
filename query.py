import chromadb

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection("spice_garden")

while True:
    question = input("\nAsk a question (or type exit): ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    results = collection.query(query_texts=[question], n_results=3)

    for number, chunk in enumerate(results["documents"][0], start=1):
        print(f"\n--- Match {number} ---")
        print(chunk)
