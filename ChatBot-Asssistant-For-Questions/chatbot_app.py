import streamlit as st
import requests

# Función para obtener la respuesta del servidor
def obtener_respuesta_usuario(question):
    try:
        response = requests.post(
            'http://127.0.0.1:5000/chat', data={'question': question}
        )
        # Verificar si la respuesta fue exitosa
        if response.status_code == 200:
            return response.text
        else:
            return f"Error: No se pudo obtener una respuesta. Código de error {response.status_code}."
    except requests.exceptions.RequestException as e:
        return f"Error al conectar con el servidor: {e}"

# Título de la aplicación
st.title("Chatbot de Información")
st.subheader("Pregunta sobre los documentos")

# Crear un contenedor para mantener la conversación
conversation_history = []

# Variable para almacenar el estado del contexto
if 'context' not in st.session_state:
    st.session_state.context = []

# Crear un formulario para la pregunta y el botón de consulta
with st.form(key='question_form', clear_on_submit=True):
    user_input = st.text_input("Escribe tu pregunta:")
    submit_button = st.form_submit_button("Enviar consulta")

# Si el usuario hace una pregunta
if submit_button:
    if user_input.strip():  # Verifica si la pregunta no está vacía
        # Mostrar la pregunta del usuario
        st.write(f"**Tú:** {user_input}")

        # Llamar a la función para obtener la respuesta del chatbot
        respuesta = obtener_respuesta_usuario(user_input)

        # Mostrar la respuesta del chatbot
        st.write(f"**Chatbot:** {respuesta}")

        # Guardar la pregunta y la respuesta en el historial
        st.session_state.context.append(("Tú", user_input))
        st.session_state.context.append(("Chatbot", respuesta))
    else:
        # Mostrar un mensaje de error si la pregunta está vacía
        st.error("Por favor, escribe una pregunta antes de enviar.")

# Mostrar el historial de la conversación
if st.session_state.context:
    st.subheader("Historial de la conversación:")
    for speaker, text in st.session_state.context:  # Mostrar en orden directo
        st.write(f"**{speaker}:** {text}")
