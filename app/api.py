from flask import Flask, request, jsonify
from app.crawler import fetch_page
from app.processor import simple_tfidf_summary, extract_keywords
from app.storage import save_document, query_documents, init_db, SessionLocal, Document

app = Flask(__name__)

# --------------------------
# Process a new document
# --------------------------
@app.route("/process", methods=["POST"])
def process():
    data = request.get_json()
    url = data.get("url")
    if not url:
        return jsonify({"error": "No URL provided"}), 400

    page = fetch_page(url)
    if not page:
        return jsonify({"error": "Failed to fetch page"}), 400

    summary = simple_tfidf_summary(page["content"])
    keywords = extract_keywords(page["content"], top_k=10)

    doc = {
        "url": page["url"],
        "title": page["title"],
        "content": page["content"],
        "summary": summary,
        "keywords": keywords,
    }
    saved = save_document(doc)

    return jsonify({
        "status": "ok",
        "document": {
            "id": saved.id,
            "url": saved.url,
            "title": saved.title,
            "summary": saved.summary,
            "keywords": saved.keywords.split(",") if saved.keywords else [],
            "content_snippet": saved.content[:200],
            "created_at": str(saved.created_at)
        }
    })

# --------------------------
# List all documents
# --------------------------
@app.route("/documents", methods=["GET"])
def documents():
    docs = query_documents(limit=100)
    return jsonify(docs)

# --------------------------
# Welcome route
# --------------------------
@app.route("/")
def home():
    return jsonify({"message": "Welcome to the Research Agent API"}), 200

# --------------------------
# Get a single document by ID
# --------------------------
@app.route("/documents/<int:doc_id>", methods=["GET"])
def get_document(doc_id):
    init_db()
    db = SessionLocal()
    doc = db.query(Document).filter(Document.id == doc_id).first()
    db.close()

    if not doc:
        return jsonify({"error": "Document not found"}), 404

    return jsonify({
        "id": doc.id,
        "url": doc.url,
        "title": doc.title,
        "summary": doc.summary,
        "keywords": doc.keywords.split(",") if doc.keywords else [],
        "content_snippet": doc.content[:200],
        "created_at": str(doc.created_at)
    })
