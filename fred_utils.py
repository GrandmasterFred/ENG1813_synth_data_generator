from pathlib import Path
import random

def create_unique_folder(base_path):
    """Create base_path if it does not exist, or base_path_1, base_path_2, etc."""
    target = Path(base_path)

    if not target.exists():
        target.mkdir(parents=True, exist_ok=False)
        return target

    counter = 1
    while True:
        candidate = target.parent / f"{target.name}_{counter}"
        if not candidate.exists():
            candidate.mkdir(parents=True, exist_ok=False)
            return candidate
        counter += 1

def return_jitter_value():
    # this returns a value between 0.9 to 0.99 to help a bit with jittering of values 
    return random.uniform(0.99, 1.02)

def return_tiny_jitter_value():
    # this returns a value between 0.9 to 0.99 to help a bit with jittering of values 
    return random.uniform(0.9998, 1.0002)

def return_big_jitter_value():
    return random.uniform(0.99, 1.01)


import csv
from itertools import zip_longest
from pathlib import Path
from typing import Any, Sequence


def lists_to_csv(
    csv_path,
    col1,
    col2,
    col3,
    headers,
    fill_value="",
):
    """Write three lists as columns in a CSV file with custom column headers."""
    output_path = Path(csv_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    rows = zip_longest(col1, col2, col3, fillvalue=fill_value)

    with output_path.open(mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)

    return output_path

def save_text_to_file(text, file_path, encoding= "utf-8"):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding=encoding)
    return path