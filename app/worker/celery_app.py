from celery import Celery

celery = Celery(
    "f1_bot",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

celery.conf.timezone = "UTC"

celery.conf.imports = (
    "app.worker.tasks",
)

celery.conf.task_routes = {
    "app.worker.tasks.update_embeddings_task": {"queue": "embeddings"},
    "app.worker.tasks.fetch_race_control_task": {"queue": "default"},
    "app.worker.tasks.fetch_overtakes_task": {"queue": "default"},
    "app.worker.tasks.fetch_pit_stops_task": {"queue": "default"},
    "app.worker.tasks.fetch_positions_task": {"queue": "default"},
    "app.worker.tasks.generate_documents_task": {"queue": "default"},
}

celery.conf.beat_schedule = {

    "fetch-race-control": {
        "task": "app.worker.tasks.fetch_race_control_task",
        "schedule": 23.0,
    },

    "fetch-overtakes": {
        "task": "app.worker.tasks.fetch_overtakes_task",
        "schedule": 29.0,
    },

    "fetch-pit-stops": {
        "task": "app.worker.tasks.fetch_pit_stops_task",
        "schedule": 31.0,
    },

    "fetch-positions": {
        "task": "app.worker.tasks.fetch_positions_task",
        "schedule": 37.0,
    },

    "generate-documents": {
        "task": "app.worker.tasks.generate_documents_task",
        "schedule": 180.0,
    },

    "update-embeddings": {
        "task": "app.worker.tasks.update_embeddings_task",
        "schedule": 300.0,
    }
}