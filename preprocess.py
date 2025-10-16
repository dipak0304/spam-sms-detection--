# src/preprocess.py

import re
import string

def clean_text(text):
    """Basic text cleaning: lowercase, remove urls, punctuation."""
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)  # remove links
    text = text.translate(str.maketrans("", "", string.punctuation))  # remove punctuation
    return text
