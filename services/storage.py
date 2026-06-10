import json

DATABASE = "data/database.json"


def load_data():

    with open(DATABASE, "r") as file:
        return json.load(file)


def save_data(data):

    with open(DATABASE, "w") as file:
        json.dump(data, file, indent=4)