import hashlib
import os
import json

HASH_FILE = "hashes.json"

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()

#Lay danh sach cac file trong thu muc
def get_files(path):
    files = []

    if not os.path.exists(path):
        raise FileNotFoundError(f"Path does not exist: {path}")

    if os.path.isfile(path):
        return [path]

    for root, _, filenames in os.walk(path):
        for name in filenames:
            files.append(os.path.join(root, name))

    return files

#luu hash vao file json
def save_hashes(data):
    with open(HASH_FILE, "w") as f:
        json.dump(data, f, indent=4)

#Load hash tu file json
def load_hashes():
    if not os.path.exists(HASH_FILE):
        return {}

    with open(HASH_FILE, "r") as f:
        return json.load(f)
    
#Interface nguoi dung
def init_hash(path):
    files = get_files(path)
    hashes = {}

    for file in files:
        hashes[file] = calculate_hash(file)

    save_hashes(hashes)
    print("Hashes stored successfully.")

#Check hash va thong bao neu co thay doi
def check_hash(path):
    old_hashes = load_hashes()
    files = get_files(path)

    for file in files:
        new_hash = calculate_hash(file)
        old_hash = old_hashes.get(file)

        if not old_hash:
            print(f"{file}: New file detected")
        elif new_hash != old_hash:
            print(f"{file}: Modified (Hash mismatch)")
        else:
            print(f"{file}: Unmodified")

#Update hash sau khi da check
def update_hash(path):
    hashes = load_hashes()
    files = get_files(path)

    for file in files:
        hashes[file] = calculate_hash(file)

    save_hashes(hashes)
    print("Hash updated successfully.")

#