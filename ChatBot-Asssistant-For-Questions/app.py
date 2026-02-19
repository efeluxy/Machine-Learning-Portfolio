from flask import Flask, request, jsonify, render_template
from groq import Groq
from utils.embeddings import get_embedding
from utils.search import search
import os

app = Flask(__name__)

groq_client = Groq(api_key="your_api_kei_from_Groq")  # Reemplazar con tu clave API Groq

@app.route('/')
def home():
    return 'El servidor Flask está funcionando correctamente'

@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_input = request.form['question']
        
        if not user_input:
            return "La pregunta no puede estar vacía.", 400  # Respuesta en texto plano, error 400

        # Paso 1: Obtener el embedding de la consulta del usuario
        query_embedding = get_embedding(user_input)
        
        # Paso 2: Realizar la búsqueda en los embeddings pre-calculados
        context_indexes = search(query_embedding)
        
        # Paso 3: Cargar los documentos relevantes
        context = []
        for index in context_indexes:
            filename = f"data/processed/documento_{index}.txt"
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as f:
                    context.append(f.read())
            else:
                print(f"Archivo {filename} no encontrado.")
        
        if not context:
            context = ["No se encontró información relevante sobre este tema."]
        
        context = "\n".join(context)
        print("Contexto enviado al modelo:", context)

        # Paso 4: Enviar el contexto al modelo Groq para generar la respuesta
        response = groq_client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "system", "content": "Responde únicamente con la información relevante de los documentos proporcionados, sin agregar contenido adicional ni disculpas."},
            {"role": "user", "content": context + "\nPregunta: " + user_input}
        ]

        )

        # Devuelvo el texto plano como respuesta
        return response.choices[0].message.content

    except Exception as e:
        print(f"Error en el procesamiento de la solicitud: {e}")
        return str(e), 500  # Devuelvo el error como texto plano

if __name__ == '__main__':
    app.run(debug=True)