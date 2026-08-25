# 🤖 AI Resume RAG — Intelligent Resume Search & Question Answering System

An AI-powered **Resume Retrieval-Augmented Generation (RAG)** system that allows users to search and ask questions about multiple resumes using semantic search and Large Language Models.

The project processes resume PDFs, extracts their text, splits the content into meaningful chunks, generates vector embeddings, stores them in a vector database, and retrieves the most relevant information for answering user queries.

---

## 📌 Project Overview

Recruiters often need to review hundreds of resumes to find candidates with specific skills, education, experience, and projects.

This project solves that problem by building an AI-powered resume search system.

Instead of manually searching through every PDF, a user can ask questions such as:

> "Find candidates with Python and SQL experience."

> "Which candidates have Power BI experience?"

> "Who has an MCA degree?"

> "Which candidates have Machine Learning projects?"

The system retrieves relevant resume information and uses an LLM to generate a meaningful answer.

---

# 🎯 Objectives

The main objectives of this project are:

* Automate resume document processing
* Extract text from PDF resumes
* Split resume text into smaller chunks
* Generate semantic embeddings
* Store embeddings in a vector database
* Perform similarity-based semantic search
* Retrieve relevant resume information
* Use an LLM to generate contextual answers
* Build an easy-to-use AI interface
* Demonstrate a real-world RAG application

---

# 🏗️ RAG Architecture

```text
                    AI RESUME RAG SYSTEM

                         User Query
                             │
                             ▼
                    ┌─────────────────┐
                    │   User / UI     │
                    │    Streamlit    │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Query Embedding │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ FAISS Vector DB │
                    └────────┬────────┘
                             │
                             ▼
                    Relevant Resume
                         Chunks
                             │
                             ▼
                    ┌─────────────────┐
                    │   Retriever     │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Gemini / LLM    │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ AI Generated    │
                    │     Answer      │
                    └─────────────────┘
```

---

# 🔄 Document Processing Pipeline

The resume processing pipeline is:

```text
Resume PDFs
     ↓
PDF Text Extraction
     ↓
Document Pages
     ↓
Text Chunking
     ↓
Text Embeddings
     ↓
FAISS Vector Database
     ↓
Semantic Retrieval
     ↓
LLM
     ↓
Final Answer
```

---

# 📂 Project Structure

```text
AI-Resume-Rag/
│
├── resumes/
│   ├── resume_01_Priya_Sharma.pdf
│   ├── resume_02_Rohan_Verma.pdf
│   ├── resume_03_Ankit_Patel.pdf
│   ├── ...
│   └── resume_20_Akki_Mujawdiya.pdf
│
├── load_resumes.py
├── chunk_resumes.py
├── create_embeddings.py
├── app.py
│
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
├── meaning/
│   ├── A1.txt
│   ├── A2.txt
│   └── A3.txt
│
└── venv/
```

### Important

The following folders/files should **not** be pushed to GitHub:

```text
venv/
.env
meaning/
__pycache__/
```

The `meaning/` folder contains personal learning notes and is excluded using `.gitignore`.

---

# 🛠️ Technologies Used

## Programming Language

* Python

## AI / Machine Learning

* Sentence Transformers
* Hugging Face Embeddings
* Large Language Models
* Retrieval-Augmented Generation

## RAG / LangChain

* LangChain
* LangChain Community
* LangChain Text Splitters
* LangChain Hugging Face
* LangChain Google GenAI

## Vector Database

* FAISS

## PDF Processing

* PyPDF

## Frontend

* Streamlit

## Environment Management

* Python Virtual Environment
* Python-dotenv

---

# 📦 Libraries

Main dependencies used in the project:

```text
langchain-community
langchain-text-splitters
langchain-huggingface
sentence-transformers
pypdf
faiss-cpu
python-dotenv
streamlit
langchain-google-genai
```

---

# 📄 Step 1 — Resume Loading

The first step is extracting text from PDF resumes.

File:

```text
load_resumes.py
```

The project uses:

```python
from langchain_community.document_loaders import PyPDFLoader
```

The loader scans the `resumes/` directory and loads all PDF files.

Example:

```text
20 Resume PDFs
      ↓
PyPDFLoader
      ↓
22 Pages
```

The loaded documents contain:

* Resume text
* Source file
* Page number
* PDF metadata

---

# ✂️ Step 2 — Text Chunking

File:

```text
chunk_resumes.py
```

Large documents are not directly sent to the embedding/retrieval system.

Instead, the text is divided into smaller chunks.

The project uses:

```python
RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
```

### Configuration

```text
Chunk Size    = 500 characters
Chunk Overlap = 50 characters
```

The current dataset produced:

```text
22 Pages
   ↓
106 Chunks
```

### Why chunking?

Chunking helps:

* Improve retrieval accuracy
* Reduce unnecessary context
* Preserve relevant information
* Make semantic search more efficient

---

# 🧠 Step 3 — Embeddings

File:

```text
create_embeddings.py
```

Text cannot be directly searched semantically by a vector database.

Therefore, each text chunk is converted into a numerical vector.

The project uses:

```text
sentence-transformers/all-MiniLM-L6-v2
```

Example:

```text
"Python SQL Power BI"
          ↓
   Embedding Model
          ↓
[0.12, -0.45, 0.78, ...]
```

The `all-MiniLM-L6-v2` model generates:

```text
384-dimensional vectors
```

These vectors represent the semantic meaning of the resume text.

---

# 🗄️ Step 4 — FAISS Vector Database

The generated embeddings can be stored in **FAISS**.

FAISS stands for:

> Facebook AI Similarity Search

FAISS allows the system to efficiently search for vectors that are most similar to a user's query.

Example:

```text
User Query:

"Candidates with Python and Power BI"
                ↓
         Query Embedding
                ↓
         FAISS Similarity Search
                ↓
       Relevant Resume Chunks
```

---

# 🔍 Step 5 — Semantic Retrieval

Traditional keyword search looks for exact words.

RAG uses semantic similarity.

For example:

```text
Query:
"Data visualization experience"
```

The system may retrieve:

```text
Power BI
Tableau
Matplotlib
Seaborn
Dashboards
```

even when the exact phrase "Data visualization experience" is not present.

This makes the system more intelligent than simple keyword matching.

---

# 🤖 Step 6 — LLM / Gemini

After retrieving the most relevant resume chunks, the retrieved information is provided to an LLM.

The LLM uses:

```text
User Question
      +
Retrieved Resume Context
      ↓
     LLM
      ↓
Contextual Answer
```

The system can be integrated with Google Gemini through LangChain.

---

# 🖥️ Step 7 — Streamlit Application

The final application can be served through Streamlit.

Run:

```powershell
streamlit run app.py
```

The application can provide an interface where users can:

* Search resumes
* Ask questions
* Find candidates
* Query candidate skills
* Retrieve relevant resume information
* Get AI-generated answers

---

# 💬 Example Queries

The system can answer questions such as:

### Skills

```text
Which candidates know Python?
```

```text
Who has experience with Power BI?
```

```text
Find candidates with SQL and Machine Learning skills.
```

### Education

```text
Which candidates have an MCA degree?
```

```text
Who has a Bachelor's degree in Computer Science?
```

### Projects

```text
Which candidates have Machine Learning projects?
```

```text
Who has built a Power BI dashboard?
```

### Candidate Search

```text
Find candidates suitable for a Data Analyst role.
```

```text
Find candidates with Python, SQL, Excel and Power BI.
```

---

# 📊 Current Dataset

The current project contains:

```text
Total Resume PDFs  : 20
Total Pages        : 22
Total Text Chunks  : 106
Embedding Model    : all-MiniLM-L6-v2
Vector Dimensions  : 384
```

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Move into the project:

```bash
cd AI-Resume-Rag
```

---

# 🐍 2. Create Virtual Environment

Windows:

```powershell
python -m venv venv
```

Activate:

```powershell
venv\Scripts\activate
```

You should see:

```text
(venv)
```

in your terminal.

---

# 📦 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

---

# 🔑 4. Environment Variables

Create a `.env` file in the project root.

Example:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

Never upload `.env` to GitHub.

Make sure `.gitignore` contains:

```gitignore
.env
```

---

# ▶️ Running the Project

## Step 1 — Load Resumes

```powershell
python load_resumes.py
```

Expected:

```text
Loading: resume_01_Priya_Sharma.pdf
Loading: resume_02_Rohan_Verma.pdf
...
RESUME LOADING COMPLETED
Total pages loaded: 22
```

---

## Step 2 — Create Chunks

```powershell
python chunk_resumes.py
```

Expected:

```text
Total pages loaded: 22

============================================================
RESUME CHUNKING COMPLETED
Total chunks created: 106
```

---

## Step 3 — Test Embeddings

```powershell
python create_embeddings.py
```

Expected:

```text
Total chunks available: 106

Loading embedding model...
Embedding model loaded successfully!

Creating test embedding...

Embedding created successfully!
Vector dimensions: 384
```

---

## Step 4 — Run Streamlit

After completing the vector database and RAG pipeline:

```powershell
streamlit run app.py
```

The application will open in the browser.

---

# 🔐 Security

API keys and private configuration should never be committed to GitHub.

Use:

```text
.env
```

for secrets.

Example `.gitignore`:

```gitignore
venv/
__pycache__/
*.pyc
.env
meaning/
.vscode/
.DS_Store
Thumbs.db
```

---

# 🚫 Files Not Uploaded to GitHub

The following are intentionally excluded:

```text
venv/
.env
meaning/
__pycache__/
```

### Why?

`venv/`

Contains the complete Python virtual environment and can be recreated using:

```powershell
python -m venv venv
```

`.env`

Contains secret API keys.

`meaning/`

Contains personal learning notes and explanations.

`__pycache__/`

Contains Python-generated cache files.

---

# 🧩 Why RAG?

A normal LLM may not know the information contained inside your private resume collection.

RAG solves this by providing relevant documents to the model at query time.

Without RAG:

```text
User Question
      ↓
LLM
      ↓
General Answer
```

With RAG:

```text
User Question
      ↓
Embedding
      ↓
Vector Search
      ↓
Relevant Resume Chunks
      ↓
LLM
      ↓
Context-Aware Answer
```

---

# ⭐ Key Features

* 📄 Multiple PDF resume processing
* 🔍 Semantic resume search
* 🧠 AI-powered question answering
* ✂️ Intelligent text chunking
* 🔢 Vector embeddings
* 🗄️ FAISS similarity search
* 🤖 LLM-powered responses
* 📑 Resume metadata preservation
* 🖥️ Streamlit user interface
* 🔐 Environment variable support
* 🐍 Modular Python architecture

---

# 📈 Future Improvements

Possible future improvements include:

* Candidate ranking
* Resume score calculation
* Job description matching
* Skill extraction
* Experience filtering
* Education filtering
* Recruiter dashboard
* Candidate comparison
* Resume summarization
* Multi-query retrieval
* Hybrid keyword + semantic search
* Advanced metadata filtering
* Conversation memory
* Deployment to Streamlit Cloud
* Docker support
* Authentication

---

# 🧪 Example RAG Workflow

Suppose a recruiter asks:

```text
Find candidates with Python, SQL and Power BI experience.
```

The system performs:

```text
1. Receive user query
        ↓
2. Convert query into embedding
        ↓
3. Search FAISS
        ↓
4. Find semantically similar resume chunks
        ↓
5. Retrieve relevant candidate information
        ↓
6. Send context + query to LLM
        ↓
7. Generate final response
```

Example response:

```text
Candidates matching the requirements:

1. Priya Sharma
   - Python
   - SQL
   - Power BI
   - Data Analysis experience

2. Candidate B
   - Python
   - SQL
   - Power BI
   - Dashboard projects
```

---

# 🧠 Concepts Demonstrated

This project demonstrates practical knowledge of:

### Python

* Functions
* Modules
* File handling
* Virtual environments
* Exception handling

### NLP

* Text preprocessing
* Text chunking
* Semantic representation
* Embeddings

### Generative AI

* Large Language Models
* Prompting
* Retrieval-Augmented Generation
* Context-aware question answering

### Vector Search

* Vector embeddings
* Similarity search
* FAISS
* Semantic retrieval

### LangChain

* Document loaders
* Document objects
* Text splitters
* Embeddings
* Retrievers
* LLM integration

### Deployment

* Streamlit
* Environment variables
* Git
* GitHub

---

# 🎯 Interview Explanation

If an interviewer asks:

### "Explain your AI Resume RAG project."

You can answer:

> "I developed an AI-powered Resume RAG system that allows recruiters to search and ask questions about multiple PDF resumes. I first extract resume content using PyPDFLoader, then split the documents into smaller chunks using RecursiveCharacterTextSplitter. I convert these chunks into 384-dimensional embeddings using the all-MiniLM-L6-v2 Sentence Transformer model and store them in a FAISS vector database for semantic similarity search. When a user asks a question, the system retrieves the most relevant resume chunks and provides them as context to an LLM such as Gemini, which generates a contextual response. I also use Streamlit to provide an interactive user interface."

---

# 💼 Resume / CV Project Description

You can mention this project on your resume as:

**AI Resume RAG — Intelligent Resume Search & Question Answering System**

> Built an AI-powered Retrieval-Augmented Generation system for semantic search and question answering across multiple PDF resumes. Implemented PDF document loading, recursive text chunking, Sentence Transformer embeddings, FAISS vector search, and LLM-based contextual response generation using LangChain and Gemini. Developed a Streamlit interface for recruiter-oriented resume querying.

---

# 🏷️ Skills Demonstrated

```text
Python
LangChain
RAG
Generative AI
NLP
Sentence Transformers
Hugging Face
FAISS
Vector Database
Google Gemini
PDF Processing
Streamlit
Git
GitHub
```

---

# 👩‍💻 Author

**Akki Mujawdiya**

MCA — AI/ML / Data Science

Interested in:

* Artificial Intelligence
* Machine Learning
* Generative AI
* Data Science
* Data Analytics
* RAG Systems

---

# ⭐ Project Status

```text
PDF Loading          ✅ Completed
Text Extraction      ✅ Completed
Text Chunking        ✅ Completed
Embeddings           🚧 In Progress
FAISS Vector DB      🚧 In Progress
Retriever            🚧 In Progress
LLM Integration      🚧 In Progress
Streamlit UI         🚧 In Progress
Deployment           ⏳ Planned
```

---

# 📜 License

This project is created for educational, portfolio, and demonstration purposes.

---

## 🚀 Final Pipeline

```text
                AI RESUME RAG

             Resume PDF Files
                     │
                     ▼
              PyPDFLoader
                     │
                     ▼
              Extracted Text
                     │
                     ▼
          Recursive Text Splitter
                     │
                     ▼
                106 Chunks
                     │
                     ▼
        Sentence Transformer Model
                     │
                     ▼
            384-D Embeddings
                     │
                     ▼
              FAISS Database
                     │
                     ▼
              Semantic Search
                     │
                     ▼
              Relevant Chunks
                     │
                     ▼
              Google Gemini
                     │
                     ▼
              AI Response
                     │
                     ▼
             Streamlit Interface
```

**Built with Python, LangChain, Hugging Face, FAISS, Gemini and Streamlit.**
