<h1 style="text-align: center;">Document Q&A Microservice (RAG)</h1>

## Project Overview

This project implements **Task 1 – Document Q&A Microservice (RAG)** from the 
**AI Engineer – Round 1 Assignment**.

The application allows users to upload a PDF document and ask questions related
to its content using a Retrieval-Augmented Generation (RAG) approach.

---

## Task Selected

✅ **Task 1: Document Question Answering using RAG**

---

## How It Works

1. Upload a PDF document  
2. Extract text from the document  
3. Split text into smaller chunks  
4. Convert chunks into embeddings  
5. Store embeddings using FAISS  
6. Retrieve relevant chunks for a question  
7. Generate an answer from retrieved context  

---

## Tech Stack

- Python  
- Flask  
- PyPDF2  
- sentence-transformers  
- FAISS  
- Hugging Face Transformers  

---

## Project Structure

RAG_App/ <br>
├── app.py <br>
├── llm.py <br>
├── query.py <br>
├── upload.py <br>
├── vectors.py <br>
├── templates/ <br>
│ └── index.html <br>
├── uploads/ <br>
├── requirements.txt <br>
└── README.md

---

## Setup.sh

```bash
#!/bin/bash

echo "Creating virtual environment..."
python -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Setup completed!"
```

`setup.sh` is a **simple shell script** that:
- Creates a virtual environment
- Activates it
- Installs required packages

---

## API Endpoints

- **POST /upload** – Upload PDF document  
- **POST /query** – Ask a question

---

## Setup Instructions

```bash
bash setup.sh
python app.py
```

## Open browser at:

http://127.0.0.1:5000

## Notes
<li>Only one document is handled at a time.</li>
<li>Data is stored in memory.</li>
<li>Answers are generated only from uploaded documents.</li>

---

# Author
Syed Zubair Yousuff
