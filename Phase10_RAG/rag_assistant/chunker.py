def split_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be non-negative and smaller than chunk_size")

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size

        chunks.append(text[start:end])

        start += chunk_size - overlap

    return chunks

# text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# chunks = split_text(text, chunk_size=10, overlap=3)
# print(chunks)