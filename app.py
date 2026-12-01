import os
import streamlit as st
from google import genai

st.set_page_config(page_title="Hackathon AI Starter", page_icon="⚡")
st.title("⚡ Hackathon AI Prototype")

env_key = os.getenv("GEMINI_API_KEY")
sidebar_key = st.sidebar.text_input(
    "Gemini API Key (optional if exported)", type="password"
)
api_key = sidebar_key or env_key

model_id = st.sidebar.selectbox(
    "Model",
    ["gemini-4-hydrogen", "gemini-3.5-flash-lite", "gemini-3.8-flash"],
    index=0,
)

prompt = st.text_area(
    "Enter your prompt:",
    placeholder="Explain how a 4-stroke engine works in 3 crisp bullet points.",
)

if st.button("Generate", type="primary"):
    if not api_key or api_key == "paste-your-key-here":
        st.error("Export your real GEMINI_API_KEY in Konsole or paste it in the sidebar.")
    elif not prompt.strip():
        st.warning("Enter a prompt before clicking Generate.")
    else:
        try:
            client = genai.Client(api_key=api_key)
            with st.spinner("Calling Gemini..."):
                response = client.models.generate_content(
                    model=model_id,
                    contents=prompt,
                )
            st.markdown(response.text)
        except Exception as e:
            st.error(f"API Error: {e}")
