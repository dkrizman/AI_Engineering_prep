

def chunk_document(content: str, chunk_size: int, overlap: int = 0) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be non-negative and smaller than chunk_size")
    chunks = []
    start = 0
    while start < len(content):
        end = start + chunk_size
        chunks.append(content[start:end])
        start = end - overlap
    return chunks

# test
# chunks = chunk_document("This is a test document.", 5, 2)
# print(chunks)
