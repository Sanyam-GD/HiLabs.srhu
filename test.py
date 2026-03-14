import os

from src.utils import (
    load_json,
    save_json,
    find_json_file,
    get_all_chart_folders
)

from src.evaluator import evaluate_entities


DATASET_PATH = "workshop_test_data"
OUTPUT_PATH = "output"


def main():

    if not os.path.exists(OUTPUT_PATH):
        os.makedirs(OUTPUT_PATH)

    folders = get_all_chart_folders(DATASET_PATH)

    for folder in folders:

        folder_name = os.path.basename(folder)

        json_file = find_json_file(folder)

        if not json_file:
            continue

        data = load_json(json_file)

        evaluation = evaluate_entities(data)

        output_data = {
            "file_name": folder_name,
            **evaluation
        }

        output_file = os.path.join(
            OUTPUT_PATH,
            f"{folder_name}.json"
        )

        save_json(output_data, output_file)

        print(f"Processed: {folder_name}")


if __name__ == "__main__":
    main()