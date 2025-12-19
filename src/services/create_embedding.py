from sentence_transformers import SentenceTransformer
from src.utils.config import EMBEDDING_MODEL
model=SentenceTransformer(EMBEDDING_MODEL)

def generate_embedding(chunks):

    embedding=model.encode(chunks,convert_to_numpy=True)
    return embedding.tolist()

