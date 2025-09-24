from sklearn.feature_extraction.text import TfidfVectorizer
from collections import Counter
import nltk
import re

# Download punkt if not already
try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download('punkt', quiet=True)

def simple_tfidf_summary(text: str, n_sentences: int = 3) -> str:
    if not text:
        return ""
    from nltk.tokenize import sent_tokenize
    sentences = sent_tokenize(text)
    if len(sentences) <= n_sentences:
        return " ".join(sentences)
    try:
        vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
        X = vectorizer.fit_transform(sentences)
        scores = X.sum(axis=1).A1
        ranked_idx = scores.argsort()[::-1][:n_sentences]
        summary_sentences = [sentences[i] for i in sorted(ranked_idx)]
        return " ".join(summary_sentences)
    except ValueError:
        # Happens if all sentences are stop words / empty
        return " ".join(sentences[:n_sentences])

def extract_keywords(text: str, top_k: int = 10) -> list:
    if not text:
        return []
    tokens = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    stop = set([
        "the","and","for","with","that","this","from",
        "are","was","were","have","has","had","not","but"
    ])
    filtered = [t for t in tokens if t not in stop]
    freq = Counter(filtered)
    return [w for w,_ in freq.most_common(top_k)]
