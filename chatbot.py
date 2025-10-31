import streamlit as st
import pandas as pd
import pyttsx3
import speech_recognition as sr
import tempfile

# ------------------ INITIAL SETUP ------------------
st.set_page_config(page_title="Samarth 🌾", page_icon="🌦️", layout="centered")

@st.cache_data
def load_data():
    crop_df = pd.read_csv("RS_Session_258_AU_1133_1.csv")
    rain_df = pd.read_csv("Rainfalldistrict_2.csv")

    crop_df.columns = crop_df.columns.str.strip().str.lower()
    rain_df.columns = rain_df.columns.str.strip().str.lower()
    return crop_df, rain_df

crop_df, rain_df = load_data()

engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

def speak(text):
    """Converts text to speech and plays it."""
    with tempfile.NamedTemporaryFile(delete=True) as fp:
        engine.save_to_file(text, fp.name)
        engine.runAndWait()
    st.audio(fp.name)

recognizer = sr.Recognizer()

def listen():
    """Captures voice input and converts to text."""
    with sr.Microphone() as source:
        st.info("🎤 Listening... Speak now.")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        try:
            query = recognizer.recognize_google(audio)
            st.success(f"🗣️ You said: {query}")
            return query.lower()
        except sr.UnknownValueError:
            st.error("Sorry, I didn’t catch that.")
            return None
        except sr.RequestError:
            st.error("Voice recognition service unavailable.")
            return None

# ------------------ CHATBOT LOGIC ------------------
def answer_question(query):
    query = query.lower()

    # Highest crop production
    if "highest production" in query or "top crop" in query:
        col = "production (million tonnes)" if "production (million tonnes)" in crop_df.columns else crop_df.columns[-1]
        max_crop = crop_df.loc[crop_df[col].idxmax()]
        return f"The crop with highest production is {max_crop['crop']} with {max_crop[col]} million tonnes."

    # Highest rainfall
    elif "highest rainfall" in query:
        col = "annual total (june 14 to may 15)actual"
        top_rain = rain_df.loc[rain_df[col].idxmax()]
        return f"The district with highest annual rainfall is {top_rain['district']} with {top_rain[col]} mm."

    # Lowest rainfall
    elif "lowest rainfall" in query:
        col = "annual total (june 14 to may 15)actual"
        low_rain = rain_df.loc[rain_df[col].idxmin()]
        return f"The district with lowest annual rainfall is {low_rain['district']} with {low_rain[col]} mm."

    # Compare rainfall
    elif "compare rainfall" in query:
        districts = [d.strip().capitalize() for d in rain_df["district"].values if d.lower() in query]
        if len(districts) == 2:
            d1, d2 = districts
            col = "annual total (june 14 to may 15)actual"
            val1 = rain_df.loc[rain_df["district"].str.lower() == d1.lower(), col].values[0]
            val2 = rain_df.loc[rain_df["district"].str.lower() == d2.lower(), col].values[0]
            return f"{d1} received {val1} mm rainfall while {d2} received {val2} mm rainfall."
        else:
            return "Please mention exactly two districts to compare."

    else:
        return "Sorry, I can currently answer only crop and rainfall-related questions."

# ------------------ STREAMLIT UI ------------------
st.title("🌾 Project Samarth – AI Chatbot for Crop & Rainfall Analysis")
st.write("Ask questions about rainfall ☔ and crop production 🌿")

mode = st.radio("Choose input mode:", ["Text", "Voice"])

if mode == "Text":
    query = st.text_input("Type your question:")
    if st.button("Ask"):
        if query:
            ans = answer_question(query)
            st.success(ans)
            speak(ans)

elif mode == "Voice":
    if st.button("🎙️ Speak Now"):
        query = listen()
        if query:
            ans = answer_question(query)
            st.success(ans)
            speak(ans)

st.markdown("---")
st.caption("Developed by Tejaswini • Powered by Streamlit & Data Science 🌾")
