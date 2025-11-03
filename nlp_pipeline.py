import re
import nltk
from nltk.corpus import stopwords
from transformers import pipeline, MarianMTModel, MarianTokenizer
import torch
import spacy

# Try importing Indic NLP (tokenizer)
try:
    from indicnlp.tokenize import indic_tokenize
except ImportError:
    print("⚠️ Please install indic-nlp-library: pip install indic-nlp-library")

# Try loading SpaCy English model
try:
    nlp_spacy = spacy.load("en_core_web_sm")
except OSError:
    print("⚠️ Downloading SpaCy English model...")
    from spacy.cli import download
    download("en_core_web_sm")
    nlp_spacy = spacy.load("en_core_web_sm")

# Download stopwords if not already available
nltk.download("stopwords", quiet=True)

# Cleaning text function
def clean_text(text):
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-zA-Z\u0900-\u097F\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

# Translation function
def translate_to_en(text, source_lang="hi"):
    if source_lang == "hi":
        model_name = "Helsinki-NLP/opus-mt-hi-en"
    elif source_lang == "mr":
        model_name = "Helsinki-NLP/opus-mt-mr-en"
    else:
        raise ValueError("Unsupported language")

    tokenizer = MarianTokenizer.from_pretrained(model_name)
    model = MarianMTModel.from_pretrained(model_name)
    translated = model.generate(**tokenizer(text, return_tensors="pt", padding=True))
    english_text = tokenizer.decode(translated[0], skip_special_tokens=True)
    return english_text

# Named Entity Recognition
def extract_entities(text):
    doc = nlp_spacy(text)
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    return entities

# Summarization pipeline
summarizer = pipeline("summarization", model="google/pegasus-xsum")

def summarize_text(text):
    summary = summarizer(text, max_length=50, min_length=10, do_sample=False)
    return summary[0]["summary_text"]
