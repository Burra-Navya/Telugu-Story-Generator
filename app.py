import streamlit as st
import pandas as pd

st.set_page_config(page_title="Telugu Story Generator", page_icon="📖", layout="centered")
st.title("📖 Telugu Story Generator")
st.write("Enter 2–3 lines of a story, and it will continue based on your dataset.")

# Load dataset
try:
    df = pd.read_csv("viswam_ai.csv")
    # Check if 'Story' column exists
    if 'Story' not in df.columns:
        st.error("Column 'Story' not found in CSV. Please check your dataset.")
    else:
        dataset_stories = df['Story'].tolist()
except FileNotFoundError:
    st.error("Dataset file 'viswam_ai.csv' not found in the folder!")

# User input
prompt = st.text_area("మీ కథను ఇక్కడ ప్రారంభించండి:", height=150)

if st.button("Generate Story"):
    if not prompt.strip():
        st.warning("దయచేసి 2–3 లైన్లు ఇవ్వండి.")
    else:
        # Simple dataset match
        generated = None
        for story in dataset_stories:
            # Check if any word in prompt exists in story
            if any(word in story for word in prompt.split()):
                generated = story
                break

        if generated:
            st.subheader("Generated Story from Dataset:")
            st.write(generated)
        else:
            st.info("No matching story found in the dataset. You can extend this later with AI generation.")
