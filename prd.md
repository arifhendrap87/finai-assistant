# Product Requirement Document (PRD)

## 1. Project Overview & Objectives
* **Project Name:** FinAI: Smart Financial & Trading Assistant
* **Target Completion:** H+2 Sesi 3 (23.59 WIB)
* **Description:** FinAI adalah aplikasi chatbot interaktif berbasis web yang dibangun menggunakan framework **Streamlit** dan ditenagai oleh **Groq API** (model `llama-3.3-70b-versatile`). Chatbot ini dikembangkan khusus sebagai asisten edukasi taktis untuk strategi *scalping* pada pasangan mata uang USD/JPY. Sistem menerapkan metode **RAG (Retrieval-Augmented Generation) Tersembunyi** dengan membaca berkas basis pengetahuan lokal (`data_sumber.txt`) tanpa memerlukan interaksi unggah file dari pengguna akhir.
* **Primary Objective:** Menyediakan platform edukasi finansial dan simulasi strategi trading yang dinamis, patuh pada SOP manajemen risiko, serta memenuhi seluruh kriteria kelulusan *Final Project* Data Scientist Hacktiv8.

---

## 2. User Personas & Target Audience
* **User Persona:** Trader pemula yang ingin mempelajari mekanisme pasar, aturan batasan lot, waktu perdagangan (*timing*), dan penggunaan indikator *Pivot Points* pada instrumen USD/JPY tanpa melanggar batasan risiko keuangan.
* **Evaluator Persona:** Instruktur/Tim Akademik Hacktiv8 yang menguji integrasi parameter kreatif LLM (Sesi 3), manajemen memori riwayat obrolan (Sesi 3), serta implementasi basis pengetahuan kontekstual/RAG (Sesi 2).

---

## 3. Product Features & Requirements

### FR-1: Antarmuka Chatbot Interaktif (UI/UX)
* **Kriteria:** Menggunakan komponen khusus chatbot dari Streamlit untuk menjamin kelancaran pengalaman pengguna.
* **Komponen:** `st.chat_input` untuk menangkap pertanyaan pengguna dan `st.chat_message` untuk merender riwayat perpesanan (`user` dan `assistant`).

### FR-2: Parameter Kreatif LLM (Environment-based Configuration)
* **Kriteria:** Konfigurasi model AI dibaca dari environment variable atau Streamlit Secrets, tidak ditampilkan di frontend.
* **Variable Environment:**
    * **`GROQ_API_KEY`** (wajib) — Groq API Key.
    * **`PERSONA_STYLE`** (opsional, default: `Profesional & Analitis`) — Gaya bahasa AI: *Profesional & Analitis*, *Santai & Mudah Dipahami*, atau *Mentor Bisnis Tegas*.
    * **`TEMPERATURE`** (opsional, default: `0.3`) — Nilai kreativitas model, rentang `0.0` (deterministik) hingga `1.0` (sangat kreatif).

### FR-3: Sistem RAG Tersembunyi (Hidden Knowledge Base)
* **Kriteria:** Sistem harus mengunci jawaban LLM agar selalu patuh pada standar prosedur operasional (SOP) trading lokal yang didefinisikan di *backend*. Status pemuatan basis pengetahuan tidak ditampilkan ke pengguna.
* **Komponen:** Fungsi otomatis pembaca file teks `data_sumber.txt` saat aplikasi dimuat. Isi teks tersebut disuntikkan secara terstruktur ke dalam `system prompt` Groq API (`messages[0].role="system"`) tanpa memunculkan tombol unggah file atau notifikasi status di sisi antarmuka pengguna (UI).

### FR-4: Manajemen Memori Konteks (Session State)
* **Kriteria:** Chatbot wajib menjaga konteks percakapan sepanjang sesi aktif agar tidak amnesia (*stateful memory*).
* **Komponen:** Pemanfaatan `st.session_state` untuk merekam susunan riwayat chat dan mengirimkannya kembali dalam format array objek (`role: user/assistant`) ke Groq API pada setiap pesan baru.

---

## 4. Technical Architecture & Tech Stack
* **Frontend Framework:** Streamlit (Python-based UI)
* **Core LLM Engine:** Groq API (`llama-3.3-70b-versatile`)
* **Data Retrieval Method:** Static File Reader RAG (`data_sumber.txt`)
* **Deployment Platform:** Streamlit Community Cloud (Terintegrasi via GitHub CD)
* **Configuration:** Environment variables / Streamlit Secrets (`GROQ_API_KEY`, `PERSONA_STYLE`, `TEMPERATURE`)
* **Dependencies:** `streamlit`, `groq`

---

## 5. Deployment & CI/CD Pipeline
* **Repository Strategy:** Repositori publik di GitHub dengan nama `finai-assistant-hacktiv8`.
* **Deployment Workflow:** Menerapkan siklus **Continuous Deployment (CD)** otomatis via Streamlit Cloud. Setiap aktivitas `git push` pada berkas `app.py`, `requirements.txt`, atau `data_sumber.txt` akan langsung memicu pembangunan ulang (*rebuild*) server secara otomatis dan seketika.

---

## 6. Non-Functional Requirements (NFR)
* **Security:** Kunci API (`API Key`) tidak boleh ditulis keras (*hardcoded*) di dalam kode. API Key wajib dibaca dari environment variable (`GROQ_API_KEY`) atau Streamlit Secrets. Tidak ada input API Key di UI.
* **Compliance & Safety:** Setiap output yang dihasillkan oleh mesin AI wajib menyertakan klausul sanggahan (*regulatory disclaimer*) secara otomatis di baris akhir teks guna menegaskan bahwa sistem murni merupakan media edukasi dan bukan nasihat keuangan investasi riil.

---

## 7. Deliverables & Acceptance Criteria
1. **Tautan Repositori GitHub:** Repositori publik bernama `finai-assistant-hacktiv8` yang berisi kode bersih dan terstruktur.
2. **Tautan Aplikasi Publik:** URL aktif berakhiran `.streamlit.app` yang dapat diakses penuh oleh tim penguji.
3. **Dokumentasi Kode:** Kode mencakup manajemen *session state*, pembacaan file RAG lokal, dan penanganan error (*exception handling*) jika API key tidak valid.
