# Small local server: takes a question and returns the best matching text from ChromaDB
from http.server import BaseHTTPRequestHandler, HTTPServer
import chromadb

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection("spice_garden")


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers["Content-Length"])
        question = self.rfile.read(length).decode("utf-8")

        results = collection.query(query_texts=[question], n_results=2)
        answer = "\n\n".join(results["documents"][0])

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(answer.encode("utf-8"))


print("Search server running. Keep this window open.")
HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
