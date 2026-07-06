from app.db.mongo import documents_col

result = documents_col.delete_many({})

print(f"Deleted {result.deleted_count} documents.")