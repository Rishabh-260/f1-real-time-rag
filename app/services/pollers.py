from app.api.openf1 import (
    get_race_control,
    get_overtakes,
    get_pit_stops,
    get_positions
)

from app.db.mongo import (
    race_control_col,
    overtakes_col,
    pit_stops_col,
    positions_col
)


def poll_endpoint(
    fetch_function,
    collection,
    unique_fields,
    entity_name
):
    events = fetch_function()

    processed = 0

    for event in events:
        query = {}
        for field in unique_fields:
            query[field] = event[field]
        collection.update_one(
            query,
            {
                "$set": event
            },
            upsert=True
        )
        processed += 1
    print(
        f"Processed {processed} {entity_name}"
    )
    return processed

def poll_race_control():
    return poll_endpoint(
        fetch_function=get_race_control,
        collection=race_control_col,
        unique_fields=[
            "date",
            "message"
        ],
        entity_name="race control events"
    )

def poll_overtakes():
    return poll_endpoint(
        fetch_function=get_overtakes,
        collection=overtakes_col,
        unique_fields=[
            "date",
            "overtaking_driver_number",
            "overtaken_driver_number"
        ],
        entity_name="overtakes"
    )

def poll_pit_stops():
    return poll_endpoint(
        fetch_function=get_pit_stops,
        collection=pit_stops_col,
        unique_fields=[
            "date",
            "driver_number",
            "lap_number"
        ],
        entity_name="pit stops"
    )

def poll_positions():
    return poll_endpoint(
        fetch_function=get_positions,
        collection=positions_col,
        unique_fields=[
            "date",
            "driver_number"
        ],
        entity_name="positions"
    )