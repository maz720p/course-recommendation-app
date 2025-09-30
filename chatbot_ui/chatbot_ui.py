import streamlit as st
import requests
import re

st.set_page_config(page_title="Course Chatbot")
st.title("Course Recommendations Chatbot")
st.markdown("Tanyakan apa saja soal kursus yang kamu cari, dan saya akan bantu!")

# Inject CSS sekali aja
st.markdown("""
    <style>
    .chat-bubble {
        max-width: 70%;
        padding: 10px 15px;
        border-radius: 15px;
        margin: 5px 0;
        font-size: 16px;
        line-height: 1.4;
        word-wrap: break-word;
    }
    .user {
        background-color: #DCF8C6;
        text-align: right;
        margin-left: auto;
    }
    .bot {
        background-color: #F1F0F0;
        text-align: left;
        margin-right: auto;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Fungsi hapus tag HTML (biar jawaban nggak ada <div> dll)
def strip_html(raw_html):
    clean = re.compile('<.*?>')
    return re.sub(clean, '', raw_html)

# Tombol clear chat
col1, col2 = st.columns([6, 1])
with col2:
    if st.button("🗑️"):
        st.session_state.messages = []

# Input user
user_input = st.text_input("Tulis pertanyaan kamu:")

if st.button("Kirim") and user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    try:
        response = requests.post(
            "http://localhost:8000/chat",
            json={"message": user_input},
            timeout=30
        )
        if response.status_code == 200:
            reply_raw = response.json().get("reply", "Gagal mendapatkan jawaban.")
            reply = strip_html(reply_raw)
        else:
            reply = "Terjadi error di server backend."
    except Exception as e:
        reply = f"Tidak dapat terhubung ke backend.\n\nError: {e}"

    st.session_state.messages.append({"role": "bot", "content": reply})

# Fungsi buat tampilin chat bubble
def chat_bubble(message, is_user=True):
    css_class = "user" if is_user else "bot"
    return f'<div class="chat-bubble {css_class}">{message}</div>'

# Tampilkan semua pesan
for msg in st.session_state.messages:
    is_user = msg["role"] == "user"
    st.markdown(chat_bubble(msg['content'], is_user=is_user), unsafe_allow_html=True)
