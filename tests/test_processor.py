from app.processor import simple_tfidf_summary, extract_keywords

def test_summary_and_keywords():
    text = "Machine learning studies algorithms. It uses data to build models. ML models can generalize."
    summary = simple_tfidf_summary(text, n_sentences=1)
    assert isinstance(summary, str) and len(summary) > 0
    keywords = extract_keywords(text, top_k=3)
    assert isinstance(keywords, list) and len(keywords) > 0
