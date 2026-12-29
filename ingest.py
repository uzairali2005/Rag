import chromadb

# 1. Read the knowledge base
with open("spice_garden_knowledge_base.md", encoding="utf-8") as f:
    lines = f.read().splitlines()

# 2. Split it into chunks, one chunk per "###" section
chunks = []
section = ""
title = ""
body = []

def save():
    text = "\n".join(body).strip()
    if title and text:
        chunks.append(f"{section} - {title}\n{text}")

for line in lines:
    if line.startswith("## "):
        save()
        section, title, body = line[3:], "", []
    elif line.startswith("### "):
        save()
        title, body = line[4:], []
    else:
        body.append(line)
save()

# 3. Store the chunks in ChromaDB (saved in the chroma_db folder)
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("spice_garden")
collection.upsert(
    ids=[f"chunk_{i}" for i in range(len(chunks))],
    documents=chunks,
)

print("Stored", collection.count(), "chunks")
