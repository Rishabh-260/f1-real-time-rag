from app.api.openf1 import get_drivers
from app.db.mongo import drivers_col

drivers = get_drivers()

inserted = 0

for driver in drivers:

    drivers_col.update_one(
        {
            "driver_number": driver["driver_number"]
        },
        {
            "$set": driver
        },
        upsert=True
    )

    inserted += 1

print(f"{inserted} drivers processed.")