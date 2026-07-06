from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

client = MongoClient(MONGO_URI)

db = client[DB_NAME]

drivers_col = db["drivers"]
race_control_col = db["race_control"]
overtakes_col = db["overtakes"]
pit_stops_col = db["pit_stops"]
positions_col = db["positions"]
documents_col = db["documents"]
embedded_docs_col = db["embedded_documents"]


def initialize_indexes():
    drivers_col.create_index(
        "driver_number",
        unique=True
    )
    race_control_col.create_index(
        [
            ("date", 1),
            ("message", 1)
        ],
        unique=True
    )
    overtakes_col.create_index(
        [
            ("date", 1),
            ("overtaking_driver_number", 1),
            ("overtaken_driver_number", 1)
        ],
        unique=True
    )
    pit_stops_col.create_index(
        [
            ("date", 1),
            ("driver_number", 1),
            ("lap_number", 1)
        ],
        unique=True
    )
    positions_col.create_index(
        [
            ("date", 1),
            ("driver_number", 1)
        ],
        unique=True
    )
    documents_col.create_index(
        [
            ("source", 1),
            ("timestamp", 1),
            ("text", 1)
        ],
        unique=True
    )
    embedded_docs_col.create_index(
        "document_id",
        unique=True
    )