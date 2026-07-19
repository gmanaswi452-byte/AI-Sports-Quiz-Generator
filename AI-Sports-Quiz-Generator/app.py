import streamlit as st
from generator import generate_quiz

# Page configuration
st.set_page_config(
    page_title="AI-Powered Sports Quiz Generator",
    page_icon="🏆",
    layout="centered"
)

# Title
st.title("🏆 AI-Powered Sports Quiz Generator")
st.write("Generate engaging sports quizzes using AI, ChromaDB, and Web Search.")

# Sport selection
sports = [
    "Cricket",
    "Football",
    "Basketball",
    "Badminton",
    "Tennis",
    "Olympics",
    "Hockey"
]

sport = st.selectbox("Select Sport", sports)

# Difficulty selection
difficulty = st.selectbox(
    "Select Difficulty",
    ["Easy", "Medium", "Hard"]
)

# Generate Quiz Button
if st.button("Generate Quiz"):
    with st.spinner("Generating Quiz..."):
        quiz = generate_quiz(sport, difficulty)

    st.success("Quiz Generated Successfully!")

    st.markdown("## Quiz")
    st.write(quiz)

# Regenerate Quiz Button
if st.button("Regenerate Quiz"):
    with st.spinner("Generating New Quiz..."):
        quiz = generate_quiz(sport, difficulty)

    st.success("New Quiz Generated!")

    st.markdown("## New Quiz")
    st.write(quiz)
