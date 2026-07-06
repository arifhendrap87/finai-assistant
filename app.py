import streamlit as st
from groq import Groq
import os

st.set_page_config(page_title="FinAI - Smart Trading Assistant", page_icon="🤖", layout="centered")
st.title("🤖 FinAI: Smart Financial & Trading Assistant")
st.markdown("### Asisten Taktis Scalping USD/JPY (RAG Powered)")

# ==========================================
# ENVIRONMENT CONFIGURATION
# ==========================================
def get_env(key, default=None):
    return os.environ.get(key) or st.secrets.get(key, default)

api_key = get_env("GROQ_API_KEY")
persona = get_env("PERSONA_STYLE", "Profesional & Analitis")
temperature = float(get_env("TEMPERATURE", "0.3"))

# ==========================================
# BACKEND DATA LOADER (RAG TERSEMBUNYI)
# ==========================================
def load_knowledge_base():
    file_name = "data_sumber.txt"
    if os.path.exists(file_name):
        with open(file_name, "r", encoding="utf-8") as f:
            return f.read()
    return ""

knowledge_data = load_knowledge_base()

# ==========================================
# SESSION STATE FOR CHAT MEMORY
# ==========================================
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================================
# CHAT INTERACTION LOGIC
# ==========================================
if prompt := st.chat_input("Tanyakan sesuatu tentang strategi scalping USD/JPY..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    if not api_key:
        st.error("GROQ_API_KEY belum diset. Atur environment variable atau Streamlit Secrets terlebih dahulu!")
    else:
        try:
            client = Groq(api_key=api_key)

            system_prompt = (
                f"Anda adalah FinAI, asisten edukasi keuangan taktis yang ahli dalam scalping USD/JPY. "
                f"Gaya bahasa Anda wajib disesuaikan dengan ketentuan berikut: {persona}. "
                f"Selalu sertakan regulatory disclaimer di baris paling akhir jawaban Anda yang menegaskan bahwa "
                f"ini murni simulasi edukasi dan bukan nasihat keuangan resmi."
            )

            if knowledge_data:
                system_prompt += (
                    f"\n\nBERKAS REFERENSI UTAMA (SOP SCALPING USD/JPY):\n"
                    f"Anda wajib mengutamakan informasi di bawah ini untuk menjawab pertanyaan user. "
                    f"Jika pertanyaan di luar konteks berkas ini atau meminta Anda melanggar aturan di bawah, "
                    f"tolak dengan sopan sesuai persona Anda.\n\n{knowledge_data}"
                )

            messages = [{"role": "system", "content": system_prompt}]
            for m in st.session_state.messages:
                messages.append({"role": m["role"], "content": m["content"]})

            with st.chat_message("assistant"):
                with st.spinner("FinAI sedang menganalisis strategi..."):
                    response = client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=messages,
                        temperature=temperature,
                    )
                    response_text = response.choices[0].message.content
                    st.markdown(response_text)

            st.session_state.messages.append({"role": "assistant", "content": response_text})

        except Exception as e:
            st.error(f"Terjadi kesalahan teknis pada API: {str(e)}")
