import os

import streamlit as st
from dotenv import load_dotenv

from rag import build_vector_store, get_qa_chain

# 1. Konfigurasi Halaman
st.set_page_config(page_title="My Personal AI Assistant", page_icon="🤖")
st.title("🤖 Chat dengan AI Dokumen PDF")


# 2. Setup API Key dari .env / environment
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error(
        "GOOGLE_API_KEY tidak ditemukan.\n\n"
        "Tambahkan ke file `.env` atau environment, lalu jalankan ulang aplikasi."
    )
    st.stop()


# 3. Siapkan RAG chain (vektor store + LLM) dari PDF
@st.cache_resource
def load_qa_chain():
    vectorstore = build_vector_store(force_rebuild=False)
    return get_qa_chain(vectorstore)


try:
    with st.spinner("Menyiapkan sistem RAG dari dokumen PDF..."):
        qa_chain = load_qa_chain()
except FileNotFoundError as e:
    st.error(
        "Tidak ditemukan file PDF di folder aplikasi.\n\n"
        "Pastikan PDF sudah diletakkan di folder yang sama dengan `rag.py` dan `app.py`."
    )
    st.stop()
except Exception as e:
    st.error(f"Gagal menyiapkan sistem RAG: {e}")
    st.stop()


# 4. Memory Chat sederhana (riwayat tanya-jawab)
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# 5. Tampilkan Riwayat Chat
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 6. Input User
user_query = st.chat_input("Tulis pertanyaanmu tentang dokumen PDF di sini...")

if user_query:
    # Tampilkan dan simpan pesan user
    st.session_state.chat_history.append({"role": "Human", "content": user_query})
    with st.chat_message("Human"):
        st.markdown(user_query)

    # Panggil RAG ke dokumen PDF
    with st.chat_message("AI"):
        with st.spinner("Mencari jawaban di dokumen..."):
            try:
                result = qa_chain.invoke({"input": user_query})
                answer = result.get(
                    "answer",
                    "Maaf, saya tidak dapat menemukan jawaban untuk pertanyaan ini di dokumen.",
                )
            except Exception as e:
                answer = f"Terjadi error saat mengambil jawaban dari dokumen: {e}"

            st.markdown(answer)

    # Simpan jawaban AI ke riwayat
    st.session_state.chat_history.append({"role": "AI", "content": answer})