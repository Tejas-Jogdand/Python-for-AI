from document_loader import load_txt
from chunker import split_text
from embeddings import load_embedding_model
from vector_db import create_client, create_collection


def index_document(file_path: str):

    documents = load_txt(file_path)

    embedding_model = load_embedding_model()

    client = create_client()
    collection = create_collection(client, "my_documents")

    all_chunks = []
    all_metadata = []
    all_ids = []

    for document in documents:

        chunks = split_text(
            document["text"],
            chunk_size=30,
            overlap=5
        )

        for index, chunk in enumerate(chunks):

            all_chunks.append(chunk)

            all_metadata.append({
                **document["metadata"],
                "chunk": index
            })

            all_ids.append(
                f"{document['metadata']['source']}_{index}"
            )

    embeddings = embedding_model.encode(all_chunks).tolist()

    collection.upsert(
        ids=all_ids,
        documents=all_chunks,
        embeddings=embeddings,
        metadatas=all_metadata
    )

    print(f"Indexed {len(all_chunks)} chunks.")


# index_document()