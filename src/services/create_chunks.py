
# def chunk_text(text: str, chunk_size:int , overlap:int):
#     if chunk_size <= overlap:
#         raise ValueError("chunk_size must be > overlap")
#     chunks = []
#     start = 0
#     text_len = len(text)

#     while start < text_len:
#         end = start + chunk_size
#         chunk = text[start:end]
#         if chunk:
#             chunks.append(chunk)
        
#         start = end - overlap
#     return chunks


def chunk_by_words(text: str,max_words: int,overlap_words: int):


    if max_words <= overlap_words:
        raise ValueError("max_words must be > overlap_words")

    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + max_words
        chunk = " ".join(words[start:end]).strip()

        if chunk:
            chunks.append(chunk)

        start = end - overlap_words

    return chunks
