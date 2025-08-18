import streamlit as st
import requests
import datetime

# HOROSCOPE_API_LOCAL = "http://127.0.0.1:8000/predict"
# ASK_API_LOCAL= "http://127.0.0.1:8000/ask"

HOROSCOPE_API = "https://ai-astrologer-0gx8.onrender.com/predict"
ASK_API = "https://ai-astrologer-0gx8.onrender.com/ask"

st.set_page_config(page_title="AI Horoscope", page_icon="✨", layout="centered")
st.markdown("""
<style>
.chat-message {
    padding: 0.8rem 1rem;
    border-radius: 0.8rem;
    margin: 0.3rem 0;
    max-width: 80%;
}
.user-message {
    background-color: #007bff;
    color: white;
    margin-left: auto;
    text-align: right;
}
.bot-message {
    background-color: #f1f3f4;
    color: #333;
    margin-right: auto;
}
</style>
""", unsafe_allow_html=True)

st.title("🔮 AI Astrology App")

tabs = st.tabs(["🌟 Horoscope", "💬 Chat with AI"])

with tabs[0]:
    st.subheader("✨ Personalized Horoscope")
    with st.form("horoscope_form"):
        name = st.text_input("Name")
        date_of_birth = st.date_input("Date of Birth", min_value=datetime.date(1900, 1, 1))
        time_of_birth = st.time_input("Time of Birth")
        place_of_birth = st.text_input("Place of Birth")

        submitted = st.form_submit_button("🔮 Generate Horoscope")

    if submitted:
        if not name or not place_of_birth:
            st.error("⚠️ Please fill all fields.")
        else:
            payload = {
                "name": name,
                "date_of_birth": str(date_of_birth),
                "time_of_birth": str(time_of_birth),
                "place_of_birth": place_of_birth
            }

            try:
                with st.spinner("🔮 Calculating your horoscope..."):
                    response = requests.post(HOROSCOPE_API, json=payload)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    st.success("✨ Horoscope Generated!")
                    
                    st.markdown(
                        f"""
                        <div style="padding:20px; border-radius:15px; background-color:#f9f9f9; 
                                    color:black">
                            <h2 style="text-align:center;">🌟 {data['name']}'s Horoscope 🌟</h2>
                            <p><b>♈ Zodiac:</b> {data['zodiac']}</p>
                            <p><b>💎 Traits:</b> {data['traits']}</p>
                            <p><b>🎨 Lucky Color:</b> {data['lucky_color']}</p>
                            <p><b>🔢 Lucky Number:</b> {data['lucky_number']}</p>
                            <p><b>⏳ Time Influence:</b> {data['time_influence']}</p>
                            <p><b>📍 Place:</b> {data['place']}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                else:
                    st.error(f"⚠️ Error: {response.json().get('detail', 'Something went wrong')}")
            
            except Exception as e:
                st.error(f"❌ Failed to connect to backend: {str(e)}")

with tabs[1]:
    st.subheader("💬 Chat with AI Astrologer")

    if "messages" not in st.session_state:
        st.session_state.messages = []
        st.session_state.profile = {}

    
    if not st.session_state.profile:
        st.info("📝 Enter your details to start chatting")
        name = st.text_input("Name")
        dob = st.date_input("Date of Birth", min_value=datetime.date(1900, 1, 1))
        tob = st.time_input("Time of Birth", key="chat_tob")
        pob = st.text_input("Place of Birth")

        if st.button("Start Chat"):
            if name and pob:
                st.session_state.profile = {
                    "name": name,
                    "date_of_birth": str(dob),
                    "time_of_birth": str(tob),
                    "place_of_birth": pob
                }
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": f"Hello {name}! 🌟 I'm your AI astrologer. Ask me anything about your life, career, or future."
                })
                st.rerun()
            else:
                st.error("⚠️ Please enter at least name and place of birth.")

    else:
        for msg in st.session_state.messages:
            css = "user-message" if msg["role"] == "user" else "bot-message"
            prefix = "" if msg["role"] == "user" else "🔮 "
            st.markdown(f'<div class="chat-message {css}">{prefix}{msg["content"]}</div>', unsafe_allow_html=True)

        user_input = st.chat_input("Type your question...")
        if user_input:
            st.session_state.messages.append({"role": "user", "content": user_input})

            payload = {**st.session_state.profile, "question": user_input}
            try:
                response = requests.post(ASK_API, json=payload)
                if response.status_code == 200:
                    ans = response.json()["answer"]
                    st.session_state.messages.append({"role": "assistant", "content": ans})
                else:
                    st.session_state.messages.append({"role": "assistant", "content": "⚠️ Couldn’t get an answer."})
            except Exception as e:
                st.session_state.messages.append({"role": "assistant", "content": f"❌ Error: {e}"})

            st.rerun()
