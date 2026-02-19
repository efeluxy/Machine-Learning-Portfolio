import os
from utils.embeddings import get_embedding
from utils.search import add_to_index, save_index

def index_processed_texts():
    input_folder = 'data/processed'  # Carpeta donde están los textos procesados
    embeddings = []

    # Procesar todos los archivos de texto en la carpeta "processed"
    for filename in os.listdir(input_folder):
        if filename.endswith('.txt'):
            with open(os.path.join(input_folder, filename), 'r', encoding='utf-8') as f:
                text = f.read()
                embedding = get_embedding(text)  # Generar el embedding
                embeddings.append(embedding)  # Guardar el embedding

    # Añadir los embeddings al índice FAISS
    add_to_index(embeddings)
    print(f"Se han indexado {len(embeddings)} documentos.")

    # Guardar el índice para su uso posterior
    save_index('data/processed/index.faiss')
    print("Índice guardado en 'data/processed/index.faiss'.")

# Ejecutar la indexación
index_processed_texts()