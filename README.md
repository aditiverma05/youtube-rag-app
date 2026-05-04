# 🎥 YouTube RAG Chatbot

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)
![FAISS](https://img.shields.io/badge/FAISS-00599C?style=for-the-badge&logo=meta&logoColor=white)
![HuggingFace](https://img.shields.io/badge/HuggingFace-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)

> **Ask any question from any YouTube video — powered by RAG + Google Gemini AI.**

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔍 Transcript Extraction | Automatically pulls transcript from any YouTube video |
| ✂️ Smart Chunking | Splits text into optimal chunks for better retrieval |
| 🧠 Semantic Search | Uses FAISS + HuggingFace embeddings for similarity search |
| 🤖 Gemini LLM | Generates accurate answers grounded in video context |
| ⚡ Interactive UI | Clean, real-time chat interface built with Streamlit |

---

## 🛠️ Tech Stack

- **Frontend**: Streamlit  
- **LLM**: Google Gemini API (`gemini-pro`)  
- **Embeddings**: HuggingFace `all-MiniLM-L6-v2`  
- **Vector Store**: FAISS  
- **Orchestration**: LangChain  
- **Transcript**: YouTube Transcript API  
- **Language**: Python 3.10+

---

## 📂 Project Structure

```
youtube-rag-app/
├── app.py               # Main Streamlit application
├── requirements.txt     # Python dependencies
├── .env                 # API keys (not committed)
├── .gitignore
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/aditiverma05/youtube-rag-app.git
cd youtube-rag-app
```

### 2️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Add Your API Key

Create a `.env` file in the root folder:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

> 🔑 Get your free Gemini API key at [Google AI Studio](https://makersuite.google.com/app/apikey)

### 5️⃣ Run the App

```bash
streamlit run app.py
```

---

## 💡 How It Works

```
YouTube Video ID
      ↓
Transcript Extracted (YouTube Transcript API)
      ↓
Text Split into Chunks (LangChain TextSplitter)
      ↓
Embeddings Generated (HuggingFace all-MiniLM-L6-v2)
      ↓
Stored in FAISS Vector Index
      ↓
User Question → Semantic Search → Relevant Chunks Retrieved
      ↓
Gemini LLM generates Answer based on Context
```

---

## 🧪 Example Usage

1. Enter Video ID: `zRtGL0-5rg4`
2. Ask: *"Summarize the video"* or *"What are the key takeaways?"*
3. Get an AI-generated answer grounded in the video content ✅

---



## 🌟 Roadmap / Future Improvements

- [ ] 💬 Persistent chat history across sessions
- [ ] 📄 Support for PDF & audio input
- [ ] 🔎 Advanced retrieval with reranking
- [ ] 🌍 Multi-language transcript support

---

## 👩‍💻 Author

**Aditi Verma**   

[![GitHub](https://img.shields.io/badge/GitHub-aditiverma05-181717?style=flat-square&logo=github)](https://github.com/aditiverma05)

---
