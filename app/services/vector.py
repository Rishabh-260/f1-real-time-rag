from app.db.mongo import (
    documents_col,
    embedded_docs_col
)

from app.db.chroma import collection

def get_embedded_ids():
    embedded_ids = set()
    for doc in embedded_docs_col.find():
        embedded_ids.add(
            doc["document_id"]
        )
    return embedded_ids

def get_new_documents():
    embedded_ids = get_embedded_ids()
    new_docs = []
    for doc in documents_col.find():
        if str(doc["_id"]) not in embedded_ids:
            new_docs.append(doc)
    return new_docs

def mark_as_embedded(document_id):
    embedded_docs_col.insert_one(
        {
            "document_id": str(document_id)
        }
    )

def update_vector_store():
    print("=" * 60)
    print("STARTING EMBEDDING JOB")
    print("=" * 60)
    docs = get_new_documents()
    print(f"Found {len(docs)} new documents")
    if not docs:
        print("No new documents found")
        return
    inserted = 0
    for i, doc in enumerate(docs, start=1):
        doc_id = str(doc["_id"])
        print()
        print("-" * 60)
        print(f"Document {i}/{len(docs)}")
        print(f"ID: {doc_id}")
        print(f"Source: {doc['source']}")
        print("Calling collection.add()")
        try:
            collection.add(
                ids=[doc_id],
                documents=[doc["text"]],
                metadatas=[
                    {
                        "source": doc["source"],
                        "timestamp": doc["timestamp"]
                    }
                ]
            )
            print("collection.add() completed")
            mark_as_embedded(doc["_id"])
            print("Marked as embedded")
            inserted += 1
            print(f"Progress: {inserted}/{len(docs)} embedded")
        except Exception as e:
            print()
            print("ERROR WHILE EMBEDDING")
            print(f"Document ID: {doc_id}")
            print(f"Error: {e}")
            raise
    print()
    print("=" * 60)
    print(f"Inserted {inserted} embeddings")
    print("EMBEDDING JOB FINISHED")
    print("=" * 60)   

if __name__ == "__main__":
    update_vector_store()