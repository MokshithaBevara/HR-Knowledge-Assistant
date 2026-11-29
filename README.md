# 📚 HR Knowledge Assistant

An AI-powered HR knowledge assistant built using **Retrieval-Augmented Generation (RAG)**. It allows employees to ask questions about company policies in natural language and receive context-aware answers grounded in HR handbook documents.

## 🌐 Live Demo

Try the deployed application here:

[HR Knowledge Assistant – Live Demo](https://hr-knowledge-assistant-z28edsurqjanpnppwjynqy.streamlit.app/)

## 📌 Overview

Finding specific information in lengthy HR handbooks can be time-consuming.

The HR Knowledge Assistant simplifies this process by combining semantic search, vector databases, and Large Language Models (LLMs) to retrieve relevant handbook information and generate accurate, context-aware responses.

It also supports conversational follow-up questions and displays the relevant handbook sections used to generate answers.

## ✨ Features

- **HR Policy Question Answering:** Ask questions about company policies using natural language.
- **Retrieval-Augmented Generation:** Generates responses grounded in retrieved handbook content.
- **Semantic Search:** Finds relevant information based on the meaning of user queries.
- **Flexible Embedding Providers:** Supports Ollama locally and FastEmbed for cloud deployment.
- **Vector Database:** Stores and retrieves document embeddings using ChromaDB.
- **Conversational Follow-ups:** Uses conversation history to understand contextual questions.
- **Source Attribution:** Displays relevant HR handbook sections supporting generated answers.
- **Relevance Filtering:** Applies distance-based filtering to local retrieval results.
- **Automatic Document Indexing:** Loads and indexes the HR handbook when the application starts if the database is empty.
- **Interactive Chat Interface:** Provides a conversational interface using Streamlit.

## 📸 Application Screenshot

![HR Knowledge Assistant](https://github.com/user-attachments/assets/4d92ca0f-be75-4765-9c5b-d839d0800758)

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive chat interface |
| Ollama | Local embedding generation |
| nomic-embed-text | Local text embedding model |
| FastEmbed | Cloud-compatible embedding generation |
| BAAI/bge-small-en-v1.5 | Cloud embedding model |
| ChromaDB | Vector storage and semantic retrieval |
| Groq API | LLM-powered question rewriting and response generation |
| Git & GitHub | Version control |

## 🏗️ Architecture and Workflow

The application follows a Retrieval-Augmented Generation workflow.

1. **Document Loading:** Loads the HR handbook from the data directory.
2. **Text Splitting:** Divides the handbook into smaller chunks while preserving heading hierarchy and section context.
3. **Embedding Generation:** Converts document chunks into numerical embeddings using the selected embedding provider.
4. **Vector Storage:** Stores document chunks, embeddings, and metadata in ChromaDB.
5. **Question Processing:** Converts user questions into embeddings for semantic retrieval.
6. **Context Retrieval:** Retrieves relevant handbook sections using similarity search.
7. **Follow-up Question Handling:** Rewrites contextual questions into standalone questions using conversation history.
8. **Response Generation:** Uses the Groq API to generate answers grounded in the retrieved handbook content.
9. **Source Attribution:** Identifies and displays the relevant handbook sections supporting the response.

### Embedding Configuration

The project supports two embedding configurations:

| Environment | Embedding Provider | Vector Database |
|---|---|---|
| Local development | Ollama (`nomic-embed-text`) | `chroma_db/` |
| Cloud deployment | FastEmbed (`BAAI/bge-small-en-v1.5`) | `chroma_db_cloud/` |

Separate vector databases are maintained because the embedding models produce different embedding dimensions.

## 📂 Project Structure

```text
HR-Knowledge-Assistant/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── data/
│   └── Hrhandbook.txt
│
├── src/
│   ├── config.py
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── ingest.py
│   ├── retriever.py
│   └── rag_pipeline.py
│
├── test_embeddings.py
├── test_ollama.py
├── test_rag.py
└── test_retrieval.py
```

## 🚀 Getting Started

### Prerequisites

- Python 3.12
- Ollama (for local development)
- Groq API key

### 1. Clone the repository

```bash
git clone https://github.com/MokshithaBevara/HR-Knowledge-Assistant.git
```

### 2. Navigate to the project directory

```bash
cd HR-Knowledge-Assistant
```

### 3. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Set up Ollama

Install Ollama and download the embedding model:

```bash
ollama pull nomic-embed-text
```

Ensure the Ollama service is running before starting the application.

### 6. Configure the Groq API key

Create a `.streamlit/secrets.toml` file in the project directory:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Never commit this file or expose your API key publicly.

### 7. Run the application

```bash
streamlit run app.py
```

The application automatically checks the vector database and indexes the HR handbook if it has not already been indexed.

Open the local URL displayed in your terminal.

## ☁️ Cloud Deployment

The application can be deployed using Streamlit Community Cloud.

### Deployment Steps

1. Push the project to GitHub.
2. Sign in to Streamlit Community Cloud using GitHub.
3. Select **New app**.
4. Choose the `HR-Knowledge-Assistant` repository.
5. Select the `main` branch.
6. Set the main file path to `app.py`.
7. Open the app's **Advanced settings → Secrets**.

Add the following configuration:

```toml
GROQ_API_KEY = "your_groq_api_key"
EMBEDDING_PROVIDER = "fastembed"
```

8. Save the configuration and deploy the application.

For cloud deployment, FastEmbed generates embeddings locally within the Streamlit application environment, eliminating the need for an Ollama service running on your computer.

The application automatically indexes the HR handbook when the cloud database is empty.

**Note:** The cloud vector database uses the separate `chroma_db_cloud/` directory. Its contents are not committed to GitHub and may need to be regenerated when the cloud environment restarts.

## 🧪 Testing

The project includes scripts for testing individual components:

| Test File | Purpose |
|---|---|
| `test_embeddings.py` | Tests local embedding generation |
| `test_ollama.py` | Checks Ollama integration |
| `test_retrieval.py` | Tests semantic document retrieval |
| `test_rag.py` | Tests the RAG answer-generation pipeline |

## 🔮 Future Scope

- Support for PDF and additional document formats.
- Improved retrieval accuracy and contextual relevance.
- Support for multiple HR documents.
- Persistent cloud vector storage.
- Enhanced conversational capabilities.

## 🎯 Project Objective

This project demonstrates the practical implementation of Retrieval-Augmented Generation by integrating embedding models, semantic search, vector databases, conversational question handling, and LLM-powered response generation into an interactive document question-answering application.
