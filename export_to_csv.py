import csv
from app.storage import query_documents, init_db

def export_to_csv(filename="documents.csv"):
    init_db()  
    docs = query_documents(limit=1000)  # get up to 1000 recent docs
    if not docs:
        print("No documents found in database.")
        return

    # Write to CSV
    with open(filename, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=docs[0].keys())
        writer.writeheader()
        writer.writerows(docs)

    print(f"Exported {len(docs)} documents to {filename}")

if __name__ == "__main__":
    export_to_csv()
