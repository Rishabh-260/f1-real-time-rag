from app.db.mongo import documents_col

for source in ["overtake", "pit_stop", "race_control"]:
    print(f"\n===== {source.upper()} =====")

    docs = documents_col.find(
        {"source": source}
    ).limit(5)

    for doc in docs:
        print(doc["text"])