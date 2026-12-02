import csv

from modules.text import tokenize


def load_dialogues(csv_path):
    """Load non-empty dialogue rows from a CSV with a dialogue column."""
    with csv_path.open(encoding="utf-8-sig", newline="") as dataset_file:
        reader = csv.DictReader(dataset_file)
        if not reader.fieldnames or "dialogue" not in {
            field.strip().casefold() for field in reader.fieldnames
        }:
            raise ValueError("The CSV must have a 'dialogue' column.")

        column = next(
            field for field in reader.fieldnames
            if field.strip().casefold() == "dialogue"
        )
        dialogues = [
            row[column].strip()
            for row in reader
            if row.get(column) and row[column].strip()
        ]

    if not dialogues or not any(tokenize(line) for line in dialogues):
        raise ValueError("The CSV must contain at least one dialogue sentence.")
    return dialogues
