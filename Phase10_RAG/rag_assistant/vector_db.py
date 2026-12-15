import chromadb

def create_client():
    return chromadb.PersistentClient(
        path="./chroma_db"
    )

def create_collection(client, collection_name:str):
    return client.get_or_create_collection(
        name = collection_name,
         metadata={"hnsw:space": "cosine"}
    )