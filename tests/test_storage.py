from app.storage import init_db, save_document, query_documents

def test_storage_cycle():
    init_db()
    doc = {"url":"http://example.org/test","title":"Test","content":"Some content","summary":"short","keywords":["test","content"]}
    saved = save_document(doc)
    assert saved.id is not None
    docs = query_documents(limit=5)
    assert any(d['url'] == doc['url'] for d in docs)
