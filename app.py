import streamlit as st
import pandas as pd
from nlp_pipeline import clean_text, translate_to_en, summarize_text, extract_entities
import joblib

st.set_page_config(page_title="📰 Regional News Summarizer", layout="wide")

st.title("📰 Regional News Summarizer")
st.write("Summarize and translate regional (Hindi/Marathi) news articles automatically.")

# Sidebar options
st.sidebar.header("Settings")
lang = st.sidebar.selectbox("Select Input Language", ["hi (Hindi)", "mr (Marathi)"])
lang_code = "hi" if "hi" in lang else "mr"

uploaded_file = st.file_uploader("Upload a .txt file (Hindi or Marathi)", type=["txt"])

if uploaded_file:
    text = uploaded_file.read().decode("utf-8")
    st.subheader("📜 Original Text")
    st.text_area("Input Text", text, height=200)

    if st.button("🔍 Process Article"):
        with st.spinner("Processing..."):
            clean = clean_text(text)
            st.subheader("🧹 Cleaned Text")
            st.write(clean)

            en = translate_to_en(clean, lang_code)
            st.subheader("🌐 English Translation")
            st.write(en)

            entities = extract_entities(en)
            st.subheader("🏷 Named Entities")
            st.write(entities)

            summary = summarize_text(en)
            st.subheader("🧾 Summary (English)")
            st.success(summary)

            st.subheader("✅ Done! You can now analyze or save this summary.")

else:
    st.info("⬆️ Upload a Hindi or Marathi text file to begin.")


