from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

sentences = [
    "I love learning Python",
    "Python programming is enjoyable",
    "The weather is cold today"
]

embeddings = model.encode(sentences)

print(embeddings.shape)
print(embeddings[0])