import json
import os
import tempfile
from pathlib import Path


DATA_DIRECTORY = Path(__file__).resolve().parents[2]


def read(fileName):
    file_path = DATA_DIRECTORY / fileName
    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list) or not all(isinstance(item, dict) for item in data):
        raise ValueError(f"{fileName} must contain a JSON array of objects")
    return data


def write(fileName, data):
    if not isinstance(data, list) or not all(isinstance(item, dict) for item in data):
        raise ValueError("JSON records must be a list of objects")

    file_path = DATA_DIRECTORY / fileName
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        dir=DATA_DIRECTORY,
        delete=False,
    ) as file:
        temporary_path = Path(file.name)
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.write("\n")
        file.flush()
        os.fsync(file.fileno())
    temporary_path.replace(file_path)
