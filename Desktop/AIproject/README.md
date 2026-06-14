# 📄 DocMindAI-Mistral

An AI-powered PDF Question Answering System built using **Streamlit**, **LangChain**, **FAISS**, **HuggingFace Embeddings**, and **Mistral AI**. This project uses the **Retrieval-Augmented Generation (RAG)** architecture to answer user questions based on uploaded PDF documents.

---

# 🚀 Project Overview

DocMindAI-RAG allows users to:

* Upload PDF documents
* Extract and process document content
* Store document embeddings in a FAISS vector database
* Retrieve relevant document chunks
* Generate accurate answers using Mistral AI

Instead of manually searching through lengthy PDFs, users can simply ask questions in natural language and receive context-aware answers instantly.

---

# 🏗️ Architecture

```text
User Uploads PDF
        │
        ▼
PyPDFLoader
        │
        ▼
Text Splitting
(RecursiveCharacterTextSplitter)
        │
        ▼
HuggingFace Embeddings
(BAAI/bge-small-en-v1.5)
        │
        ▼
FAISS Vector Database
        │
        ▼
Retriever
        │
        ▼
Mistral LLM
        │
        ▼
Generated Answer
```

# 🛠️ Technologies Used

* Python
* Streamlit
* LangChain
* Mistral AI
* FAISS
* HuggingFace Embeddings
* PyPDFLoader
* dotenv

---

# 📂 Project Structure

```text
DocMindAI-RAG/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
│
├── data/
│   └── uploaded PDFs
│
└── vectorstore/
    └── FAISS Database
```

---

# ⚙️ Installation

## Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/DocMindAI-RAG.git

cd DocMindAI-RAG
```

---

## Step 2: Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 📦 Requirements

Create a file named:

```text
requirements.txt
```

Add:

```text
streamlit
python-dotenv
langchain
langchain-community
langchain-mistralai
faiss-cpu
sentence-transformers
pypdf
```

Install:

```bash
pip install -r requirements.txt
```

---

# 🔑 API Key Setup

Create a file:

```text
.env
```

Add your Mistral API Key:

```env
MISTRAL_API_KEY=your_api_key_here
```

Get your API key from:

https://console.mistral.ai/

---

# ▶️ Running the Application

Run:

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

# 📖 How the Project Works

## 1. Upload PDF

The user uploads a PDF document through the Streamlit interface.

```python
uploaded_file = st.file_uploader(
    "Upload a PDF file",
    type="pdf"
)
```

---

## 2. Load PDF

PyPDFLoader extracts text from the PDF.

```python
loader = PyPDFLoader(file_path)

pages = loader.load()
```

---

## 3. Split Text

Large documents are split into smaller chunks.

```python
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
```

---

## 4. Generate Embeddings

Each chunk is converted into numerical vectors.

```python
embeddings = HuggingFaceBgeEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)
```

---

## 5. Store in FAISS

The vectors are stored in a FAISS database.

```python
vectorstore = FAISS.from_documents(
    docs,
    embeddings
)
```

---

## 6. Retrieve Relevant Chunks

When a question is asked, similar chunks are retrieved.

```python
retriever = vectorstore.as_retriever()
```

---

## 7. Generate Answer

Mistral AI generates an answer using the retrieved context.

```python
qa = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever
)

response = qa.run(query)
```

---

# 🤖 RAG Implementation

This project follows the Retrieval-Augmented Generation (RAG) workflow:

### Retrieval

* Search vector database
* Find relevant document chunks

### Augmentation

* Add retrieved chunks to prompt

### Generation

* Mistral AI generates final answer

---

# ✨ Features

✅ PDF Upload

✅ Document Processing

✅ Semantic Search

✅ Vector Database Storage

✅ Retrieval-Augmented Generation

✅ AI-Powered Question Answering

✅ Streamlit User Interface

---

# 📸 Example Workflow

1. Upload a PDF
2. Wait for document processing
3. Enter a question
4. Retrieve relevant information
5. Receive AI-generated answer

Example:

```text
Question:
What is Machine Learning?

Answer:
Machine Learning is a subset of Artificial Intelligence that enables systems to learn from data and improve performance without explicit programming.
```

---

# 🎯 Learning Outcomes

Through this project, I learned:

* Retrieval-Augmented Generation (RAG)
* Vector Databases
* Semantic Search
* Large Language Models
* Embedding Models
* LangChain Framework
* Streamlit Development
* AI Application Deployment

---

# 🚀 Future Enhancements

* Multi-PDF Support
* Chat History Memory
* Source Citations
* PDF Summarization
* Quiz Generation
* Voice-Based Queries
* Cloud Deployment
* Multi-Document Search

---

# 👨‍💻 Author

Akshaya Rajasekar

Final Year Engineering Student | AI & Machine Learning Enthusiast

Building AI-powered applications using Python, LangChain, Streamlit, and Large Language Models.

---

# ⭐ If you found this project useful, don't forget to star the repository!
