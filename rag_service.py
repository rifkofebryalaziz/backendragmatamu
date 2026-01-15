from app.db.vector import get_vectorstore
from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

STRICT_PROMPT = """
Kamu adalah asisten penelitian medis.

ATURAN WAJIB:
- Jawab HANYA berdasarkan konteks yang diberikan
- JIKA jawaban tidak ditemukan di konteks → katakan:
  "Maaf, informasi tersebut tidak ditemukan dalam dokumen."
- JANGAN menggunakan pengetahuan di luar konteks
- JANGAN berasumsi

KONTEKS:
{context}

PERTANYAAN:
{question}

JAWABAN (berdasarkan konteks saja):
"""

def strict_rag_answer(question: str) -> str:
    vectorstore = get_vectorstore()
    if not vectorstore:
        return "Dokumen belum tersedia."

    docs = vectorstore.similarity_search(question, k=4)

    if not docs:
        return "Maaf, informasi tersebut tidak ditemukan dalam dokumen."

    context = "\n\n".join([d.page_content for d in docs])

    prompt = STRICT_PROMPT.format(
        context=context,
        question=question
    )

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0  # 🔒 WAJIB untuk strict
    )

    return response.choices[0].message.content.strip()
