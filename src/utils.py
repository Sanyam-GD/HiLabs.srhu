import json
import os


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(data, file_path):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def find_json_file(folder_path):
    for file in os.listdir(folder_path):
        if file.endswith(".json"):
            return os.path.join(folder_path, file)
    return None


def get_all_chart_folders(base_path):
    folders = []
    for name in os.listdir(base_path):
        path = os.path.join(base_path, name)
        if os.path.isdir(path):
            folders.append(path)
    return folders