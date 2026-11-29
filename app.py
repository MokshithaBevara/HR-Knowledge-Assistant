import os
import streamlit as st
from groq import Groq


# Read embedding provider from Streamlit secrets
try:
    os.environ["EMBEDDING_PROVIDER"] = st.secrets.get(
        "EMBEDDING_PROVIDER", "ollama"
    )
except Exception:
    os.environ.setdefault("EMBEDDING_PROVIDER", "ollama")


from src.rag_pipeline import generate_answer
from src.vector_store import get_vector_store
from src.ingest import ingest_handbook


# Page configuration
st.set_page_config(
    page_title="HR Knowledge Assistant",
    page_icon="📚",
    layout="centered"
)


# Initialize and index the handbook only when needed
@st.cache_resource
def initialize_knowledge_base():

    collection = get_vector_store()

    if collection.count() == 0:
        ingest_handbook()
        collection = get_vector_store()

    return collection


try:
    with st.spinner("Preparing HR knowledge base..."):
        initialize_knowledge_base()

except Exception as error:
    print(f"Knowledge base initialization error: {error}")
    st.error(
        "Unable to initialize the HR knowledge base. "
        "Please check the application configuration."
    )
    st.stop()


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Initialize Groq client
api_key = st.secrets.get("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key is missing. Please configure it in Streamlit secrets.")
    st.stop()

try:
    client = Groq(api_key=api_key)

except Exception as error:
    print(f"Groq initialization error: {error}")
    st.error("Unable to initialize the Groq client.")
    st.stop()


# App heading
st.title("📚 HR Knowledge Assistant")

st.write(
    "Your AI-powered assistant for answering "
    "employee questions using the HR handbook."
)


# Clear conversation
if st.button("Clear Conversation"):
    st.session_state.messages = []
    st.rerun()


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Suggested questions
st.write("### Try asking:")

suggestions = [
    "How many casual leaves are provided per year?",
    "What is the work-from-home policy?",
    "How many weeks of maternity leave are provided?",
    "What are the working hours?"
]

for suggestion in suggestions:
    if st.button(suggestion):
        st.session_state.selected_question = suggestion


# User input
question = st.chat_input("Ask a question about HR policies...")

if "selected_question" in st.session_state:
    question = st.session_state.pop("selected_question")


# Generate response
if question:

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching the HR handbook..."):

            try:
                answer = generate_answer(
                    question,
                    client,
                    st.session_state.messages[:-1]
                )

                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as error:
                print(f"Application error: {error}")

                st.error(
                    "Something went wrong while processing your question. "
                    "Please check the application configuration and try again."
                )