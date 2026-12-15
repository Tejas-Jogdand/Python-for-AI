from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
# This model converts text into vectors of 384 dimensions.

sentences = [
    "I love eating apples.",
    "Apple released a new iPhone.",
    "Python is useful for machine learning."
]

embeddings = model.encode(sentences)

print(embeddings.shape)
 

query = "Which fruit do I enjoy eating?"

query_embedding = model.encode(query)

similarities = util.cos_sim(query_embedding, embeddings)

print(similarities)