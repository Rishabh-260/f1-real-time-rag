from app.db.mongo import (
    drivers_col,
    overtakes_col,
    pit_stops_col,
    race_control_col,
    documents_col
)

def get_driver_name(driver_number):
    if driver_number is None:
        return None
    driver = drivers_col.find_one(
        {
            "driver_number": driver_number
        }
    )
    if driver:
        return driver["full_name"]
    return f"Driver {driver_number}"
    

def save_document(source, timestamp, text):
    documents_col.update_one(
        {
            "source": source,
            "timestamp": timestamp,
            "text": text
        },
        {
            "$set": {
                "source": source,
                "timestamp": timestamp,
                "text": text
            }
        },
        upsert=True
    )
    

def process_overtakes():
    count = 0
    events = overtakes_col.find()
    for event in events:
        overtaker = get_driver_name(
            event["overtaking_driver_number"]
        )
        overtaken = get_driver_name(
            event["overtaken_driver_number"]
        )
        position = event["position"]
        timestamp = event["date"]
        text = (
            f"Timestamp: {timestamp}. "
            f"Race overtake: {overtaker} overtook "
            f"{overtaken} and moved into "
            f"position P{position}."
        )
        save_document(
            source="overtake",
            timestamp=event["date"],
            text=text
        )
        count += 1
    print(f"Generated {count} overtake documents")
    
def process_pit_stops():
    count = 0
    events = pit_stops_col.find()
    for event in events:
        driver = get_driver_name(
            event["driver_number"]
        )
        lap = event["lap_number"]
        stop_duration = event.get(
            "stop_duration"
        )
        pit_duration = event.get(
            "pit_duration"
        )
        timestamp = event["date"]
        text = (
            f"Timestamp: {timestamp}. "
            f"Pit stop event: {driver} made a pit stop "
            f"on lap {lap}. "
            f"Stationary stop time was "
            f"{stop_duration} seconds and total pit "
            f"lane time was {pit_duration} seconds."
        )
        save_document(
            source="pit_stop",
            timestamp=event["date"],
            text=text
        )
        count += 1
    print(
        f"Generated {count} pit stop documents"
    )
    
def process_race_control():
    count = 0
    events = race_control_col.find()
    for event in events:
        category = event.get(
            "category",
            "Unknown"
        )
        lap_number = event.get(
            "lap_number"
        )
        driver_number = event.get(
            "driver_number"
        )
        message = event.get(
            "message",
            ""
        )
        driver_name = get_driver_name(
            driver_number
        )
        timestamp = event["date"]
        if driver_name:
            text = (
                f"Timestamp: {timestamp}. "
                f"Race control message on lap "
                f"{lap_number}: {message}. "
                f"Related driver: {driver_name}. "
                f"Category: {category}."
            )
        else:
            text = (
                f"Timestamp: {timestamp}. "
                f"Race control message on lap "
                f"{lap_number}: {message}. "
                f"Category: {category}."
            )
        save_document(
            source="race_control",
            timestamp=event["date"],
            text=text
        )
        count += 1
    print(f"Generated {count} race control documents")
    
def generate_all_documents():
    print("Generating overtake documents...")
    process_overtakes()
    print("Generating pit stop documents...")
    process_pit_stops()
    print("Generating race control documents...")
    process_race_control()
    print("Document generation complete.")
    
if __name__ == "__main__":
    generate_all_documents()