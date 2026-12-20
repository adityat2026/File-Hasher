
import hashlib
import os
import json


def calculate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()


def scan_error(error):
    raise error


def scan_folder(folder, database_path):
    if not os.path.isdir(folder):
        raise FileNotFoundError(folder)

    database = {}

    for root, dirs, files in os.walk(
        folder, onerror=scan_error
    ):
        for filename in files:
            path = os.path.join(root, filename)

            if os.path.islink(path):
                continue

            if os.path.abspath(path) == database_path:
                continue

            relative = os.path.relpath(path, folder)
            database[relative] = calculate_hash(path)

    return database


def save_baseline(folder, database_path):
    database = scan_folder(folder, database_path)

    data = {
        "folder": os.path.abspath(folder),
        "files": database
    }

    with open(database_path, "w") as file:
        json.dump(data, file, indent=4)


def verify_integrity(folder, database_path):
    with open(database_path, "r") as file:
        data = json.load(file)

    if data["folder"] != os.path.abspath(folder):
        raise ValueError("Select the original folder.")

    original = data["files"]
    current = scan_folder(folder, database_path)

    results = []

    for path in original:
        if path not in current:
            results.append("[DELETED] " + path)

        elif original[path] != current[path]:
            results.append("[MODIFIED] " + path)

        else:
            results.append("[UNCHANGED] " + path)

    for path in current:
        if path not in original:
            results.append("[NEW] " + path)

    return results
