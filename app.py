import streamlit as st
import pandas as pd
import pyttsx3
import speech_recognition as sr

# Load datasets
crop_df = pd.read_csv("RS_Session_258_AU_1133_1.csv")
rain_df = pd.read_csv("Rainfalldistrict_2.csv")

# Clean column names
rain_df.columns = rain_df.columns.str.strip().str.lower()
crop_df.columns = crop_df.columns.str.strip().str.lower()

# Text-to-speech setup
engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

def speak(text):
    st.write(f"🤖 **Bot:** {text}")
    engine.say(text)
    engine.runAndWait()

# Speech-to-text setup
recognizer = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        st.write("🎤 Listening...")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        try:
            query = recognizer.recognize_google(audio)
            st.write(f"🗣️ You said: {query}")
            return query.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return None
        except sr.RequestError:
            speak("Voice service unavailable.")
            return None

def answer_question(query):
    query = query.lower()
    if "highest production" in query:
        col = "production (million tonnes)"
        row = crop_df.loc[crop_df[col].idxmax()]
        ans = f"The crop with highest production is {row['crop']} with {row[col]} million tonnes."
        speak(ans)
    elif "highest rainfall" in query:
        col = "annual total (june 14 to may 15)actual"
        row = rain_df.loc[rain_df[col].idxmax()]
        ans = f"The district with highest annual rainfall is {row['district']} with {row[col]} mm."
        speak(ans)
    elif "lowest rainfall" in query:
        col = "annual total (june 14 to may 15)actual"
        row = rain_df.loc[rain_df[col].idxmin()]
        ans = f"The district with lowest annual rainfall is {row['district']} with {row[col]} mm."
        speak(ans)
    else:
        speak("I can only answer questions related to crops and rainfall right now.")

# Streamlit UI
st.set_page_config(page_title="Crop & Rainfall Chatbot", page_icon="🌾")

st.title("🌾 Project Samarth - Crop & Rainfall Chatbot")
st.write("Ask questions about crop production or rainfall data below:")

mode = st.radio("Choose input mode:", ["Type", "Voice"])

if mode == "Type":
    user_query = st.text_input("Enter your question:")
    if st.button("Ask"):
        if user_query.strip():
            answer_question(user_query)
        else:
            st.warning("Please type a question.")
elif mode == "Voice":
    if st.button("🎤 Speak"):
        user_query = listen()
        if user_query:
            answer_question(user_query)
