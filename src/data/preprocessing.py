import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
nltk.download('stopwords', quiet=True)
STOPWORDS = set(stopwords.words('english'))

def clean_text(text):
    text = re.sub(r'[^a-zA-Z ]', '', text)
    text = text.lower()
    words = [w for w in text.split() if w not in STOPWORDS]
    return ' '.join(words)

def preprocess_dataset(df, text_col='text', label_col='label'):
    df[text_col] = df[text_col].apply(clean_text)
    return df