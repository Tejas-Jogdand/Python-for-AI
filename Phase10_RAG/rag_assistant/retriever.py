from embeddings import load_embedding_model
from vector_db import create_client, create_collection


def retrieve_documents(query: str, n_results: int = 3):

    model = load_embedding_model()

    client = create_client()
    collection = create_collection(client, "my_documents")

    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    return results