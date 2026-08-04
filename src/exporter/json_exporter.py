import json


def export_json(data, filename):

    with open(filename, "w") as file:

        json.dump(
            data,
            file,
            indent=4,
            default=str
        )