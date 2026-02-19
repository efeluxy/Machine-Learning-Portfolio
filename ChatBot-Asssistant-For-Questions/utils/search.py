import faiss
import numpy as np

index = faiss.IndexFlatL2(384)  # 384 es la dimensión del embedding

def add_to_index(embeddings):
    index.add(np.array(embeddings))

def search(query_embedding, k=3):
    D, I = index.search(query_embedding.reshape(1, -1), k)
    return I[0]  # Retorna los índices más cercanos

def save_index(file_path):
    faiss.write_index(index, file_path)

def load_index(file_path):
    global index
    index = faiss.read_index(file_path)
