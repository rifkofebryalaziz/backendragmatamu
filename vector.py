from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import FAISS
import os
import pickle

VECTOR_PATH = "data/vectorstore"

embedding = SentenceTransformerEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def save_vectorstore(vectorstore):
    os.makedirs(VECTOR_PATH, exist_ok=True)
    vectorstore.save_local(VECTOR_PATH)

def get_vectorstore():
    if os.path.exists(os.path.join(VECTOR_PATH, "index.faiss")):
        return FAISS.load_local(
            VECTOR_PATH,
            embedding,
            allow_dangerous_deserialization=True
        )
    return None
