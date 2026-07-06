from app.worker.celery_app import celery

from app.services.pollers import (
    poll_race_control,
    poll_overtakes,
    poll_pit_stops,
    poll_positions
)

from app.services.summary import (
    generate_all_documents
)

from app.services.vector import (
    update_vector_store
)

@celery.task
def fetch_race_control_task():
    print("Fetching race control")
    return poll_race_control()

@celery.task
def fetch_overtakes_task():
    print("Fetching overtakes")
    return poll_overtakes()

@celery.task
def fetch_pit_stops_task():
    print("Fetching pit stops")
    return poll_pit_stops()

@celery.task
def fetch_positions_task():
    print("Fetching positions")
    return poll_positions()

@celery.task
def generate_documents_task():
    print("Generating documents")
    generate_all_documents()
    return "documents_generated"


@celery.task
def update_embeddings_task():
    print("Updating embeddings")
    update_vector_store()
    return "embeddings_updated"