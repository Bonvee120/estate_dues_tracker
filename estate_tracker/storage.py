import json


DATA_FILE = "data.json"


def save_data(data):
    """Save estate data to the JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def load_data():
    """Load estate data from the JSON file."""
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return {"members": []}

    except json.JSONDecodeError:
        print("Sorry, the data file is corrupted. Starting with empty data.")
        return {"members": []}