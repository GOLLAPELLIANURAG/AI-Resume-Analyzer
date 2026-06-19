import json
import os


FILE_PATH = "data/resumes.json"


def save_resume(data):

    all_data = []

    if os.path.exists(FILE_PATH):
        try:
            with open(FILE_PATH, "r") as file:
                all_data = json.load(file)
        except:
            all_data = []

    all_data.append(data)

    with open(FILE_PATH, "w") as file:
        json.dump(all_data, file, indent=4)