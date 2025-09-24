from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base, Document
from typing import Optional

engine = create_engine("sqlite:///research_agent.db", echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

def init_db():
    Base.metadata.create_all(bind=engine)

def save_document(doc: dict) -> Optional[Document]:
    session = SessionLocal()
    try:
        existing = session.query(Document).filter_by(url=doc['url']).first()
        if existing:
            existing.title = doc.get('title', existing.title)
            existing.content = doc.get('content', existing.content)
            existing.keywords = ",".join(doc.get('keywords', []))   
            existing.summary = doc.get('summary', existing.summary) 
            session.commit()
            return existing
        d = Document(
            url=doc['url'],
            title=doc.get('title'),
            content=doc.get('content'),
            keywords=",".join(doc.get('keywords', [])),   
            summary=doc.get('summary')                    
        )
        session.add(d)
        session.commit()
        session.refresh(d)
        return d
    finally:
        session.close()

def query_documents(limit: int = 20):
    session = SessionLocal()
    try:
        rows = session.query(Document).order_by(Document.created_at.desc()).limit(limit).all()
        return [r.to_dict() for r in rows]
    finally:
        session.close()
