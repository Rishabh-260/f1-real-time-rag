import requests

BASE_URL = "https://api.openf1.org/v1"

def make_request(endpoint, params=None):
    url = f"{BASE_URL}/{endpoint}"
    response = requests.get(
        url,
        params=params,
        timeout=30
    )
    response.raise_for_status()
    return response.json()

def get_latest_session():
    return make_request(
        "sessions",
        {"session_key": "latest"}
    )

def get_drivers(session_key="latest"):
    return make_request(
        "drivers",
        {"session_key": session_key}
    )

def get_positions(session_key="latest"):
    return make_request(
        "position",
        {"session_key": session_key}
    )

def get_race_control(session_key="latest"):
    return make_request(
        "race_control",
        {"session_key": session_key}
    )

def get_pit_stops(session_key="latest"):
    return make_request(
        "pit",
        {"session_key": session_key}
    )

def get_overtakes(session_key="latest"):
    return make_request(
        "overtakes",
        {"session_key": session_key}
    )

def get_intervals(session_key="latest"):
    return make_request(
        "intervals",
        {"session_key": session_key}
    )

def get_laps(session_key="latest"):
    return make_request(
        "laps",
        {"session_key": session_key}
    )

def build_driver_map(session_key="latest"):
    drivers = get_drivers(session_key)
    driver_map = {}
    for driver in drivers:
        driver_map[driver["driver_number"]] = {
            "name": driver["full_name"],
            "team": driver["team_name"]
        }
    return driver_map

if __name__ == "__main__":
    print("Getting drivers...")
    drivers = get_drivers()
    print(f"Drivers: {len(drivers)}")
    print()
    print("Getting positions...")
    positions = get_positions()
    print(f"Position records: {len(positions)}")
    print()
    print("Getting race control...")
    race_control = get_race_control()
    print(f"Race control events: {len(race_control)}")
    print()
    print("Getting pit stops...")
    pit_stops = get_pit_stops()
    print(f"Pit stops: {len(pit_stops)}")
    print()
    print("Getting overtakes...")
    overtakes = get_overtakes()
    print(f"Overtakes: {len(overtakes)}")