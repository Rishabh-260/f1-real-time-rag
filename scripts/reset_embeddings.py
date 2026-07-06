import shutil
import os

if os.path.exists("chroma_db"):
    shutil.rmtree("chroma_db")
    print("Deleted chroma_db")
else:
    print("chroma_db not found")
