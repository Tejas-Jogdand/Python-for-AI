from vector_db import create_client, create_collection
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

sentences = [
    "React is a JavaScript library for building user interfaces.",
    "Python is widely used in artificial intelligence.",
    "Node.js allows JavaScript to run on the server."
]

embeddings = model.encode(sentences).tolist()

# print(embeddings.shape)

client = create_client()
collection = create_collection(client,"my_documents")

collection.add(
    ids=["doc_1", "doc_2", "doc_3"],
    documents=sentences,
    embeddings=embeddings,
    metadatas=[
        {"category": "food"},
        {"category": "technology"},
        {"category": "programming"}
    ]
)


query = "What technology helps build frontend applications?"

query_embedding = model.encode(query).tolist()

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=2
)

print(results["documents"])
print(results["distances"])