import os
from pypdf import PdfReader
from docx import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from app.db.vector import embedding, get_vectorstore, save_vectorstore


def load_text(file_path: str) -> str:
    if file_path.endswith(".pdf"):
        reader = PdfReader(file_path)
        return "\n".join(
            [p.extract_text() for p in reader.pages if p.extract_text()]
        )

    if file_path.endswith(".docx"):
        doc = Document(file_path)
        return "\n".join([p.text for p in doc.paragraphs])

    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def process_document(file_path: str):
    text = load_text(file_path)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    chunks = splitter.split_text(text)

    vectorstore = get_vectorstore()

    if vectorstore:
        vectorstore.add_texts(chunks)
    else:
        vectorstore = FAISS.from_texts(chunks, embedding)

    save_vectorstore(vectorstore)
