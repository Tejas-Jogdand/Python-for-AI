from retriever import retrieve_documents

query = "How many annual leaves do employees receive?"

results = retrieve_documents(query)

for document, metadata, distance in zip(
    results["documents"][0],
    results["metadatas"][0],
    results["distances"][0]
):
    print("Document:", document)
    print("Metadata:", metadata)
    print("Distance:", distance)
    print("-" * 40)