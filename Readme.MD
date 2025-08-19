🌌 AI Astrologer – LLM-Powered Horoscope Prediction with Chat Support

AI Astrologer is an AI-powered astrology assistant that predicts horoscopes based on user details (Name, Date of Birth, Time of Birth, Place of Birth) and provides interactive chat support.
It combines Machine Learning, LLMs, and Streamlit UI to deliver a modern, conversational astrology experience.

## 🚀 Live Demo

🔗 **App Link**: [AIAstro on Streamlit](https://aiastro.streamlit.app/)




✨ Features

📅 Horoscope Prediction using Date, Time, and Place of Birth.

💬 Interactive Chat Support powered by LLM (acts like an AI Astrologer).

🎨 Streamlit UI for a simple and intuitive experience.

⚡ FastAPI Backend for handling LLM predictions & astrology logic.

☁️ Render Deployment Ready (instructions below).


⚙️ Installation & Setup

1️⃣ Clone the Repository

git clone https://github.com/ARUN-CREATOR-SVG/ai_astrologer.git 

cd ai_astrologer

2️⃣ Backend Setup (FastAPI)

cd backend

pip install -r requirements.txt

uvicorn main:app --reload


Backend will run at:
👉 http://localhost:8000

3️⃣ Frontend Setup (Streamlit)

Open a new terminal:

cd frontend
pip install -r requirements.txt
streamlit run app.py


Frontend will run at:
👉 http://localhost:8501

🚀 Deployment (Render)

Push code to GitHub.

Create Render web service:

- **Root Directory**: 
  .

- **Build Command**:  
  pip install -r backend/requirements.txt

- **Start Command**:  
  uvicorn backend.main:app --host 0.0.0.0 --port 10000

Add Environment Variables

| Key                      | Value                    |
|--------------------------|--------------------------|      
| HUGGINGFACEHUB_API_TOKEN | your_huggingface_api_key |


Click Deploy 🚀

After deploying:
Replace localhost URLs with your Render deployment URL
API_BASE_URL = "https://your-app-name.onrender.com"

📸 Screenshots
Horoscope Input Form
![App Screenshot](https://i.postimg.cc/GmKVCGDw/Screenshot-2025-08-18-150249.png)

📝 Users can enter their Name, DOB, TOB, and POB.

Chat Support
💬 Ask questions and get AI-powered astrology answers in real time.
![Chat Screenshot](https://i.postimg.cc/cLP9ZhJz/Screenshot-2025-08-18-150341.png)

🛠️ Tech Stack

Frontend: Streamlit

Backend: FastAPI

LLM: Llama-3-8B-Instruct/ HuggingFace / Langchain

Deployment: Render



