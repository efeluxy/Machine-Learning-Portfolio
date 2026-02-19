import pdfplumber
import os
import re

def extract_text_from_pdf(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        text = "\n".join([page.extract_text() for page in pdf.pages if page.extract_text()])
    return re.sub(r'\s+', ' ', text)  # Limpieza básica

# Procesar todos los PDFs en la carpeta "documentos"
def process_pdfs():
    input_folder = 'data/documentos'
    output_folder = 'data/processed'

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        if filename.endswith('.pdf'):
            pdf_path = os.path.join(input_folder, filename)
            text = extract_text_from_pdf(pdf_path)
            save_text(text, filename.replace('.pdf', ''))

def save_text(text, filename):
    with open(f"data/processed/{filename}.txt", "w", encoding="utf-8") as f:
        f.write(text)

# Ejecuta el procesamiento
process_pdfs()
