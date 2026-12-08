import json
import os

# Build paths relative to this script's folder
base_dir = os.path.dirname(os.path.abspath(__file__))
sample_txt = os.path.join(base_dir, "sample_notes.txt")
sample_json = os.path.join(base_dir, "sample_config.json")


# To write text to a file (overwrites if file exists)
    # use with open(path, "w") → automatically closes the file
with open(sample_txt, "w", encoding="utf-8") as f:
    f.write("Line 1: Python Basics\n")
    f.write("Line 2: NumPy Arrays\n")

print("File written successfully", "\n")
    # Output : File written successfully


# To read the entire file content
    # use with open(path, "r") and .read()
with open(sample_txt, "r", encoding="utf-8") as f:
    content = f.read()

print(content)
    # Output :
    # Line 1: Python Basics
    # Line 2: NumPy Arrays


# To append text without erasing existing content
    # use mode "a"
with open(sample_txt, "a", encoding="utf-8") as f:
    f.write("Line 3: Pandas DataFrames\n")


# To read a file line by line
    # iterate directly over the file object
with open(sample_txt, "r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, start=1):
        print(f"{line_num} → {line.strip()}")
print()
    # Output :
    # 1 → Line 1: Python Basics
    # 2 → Line 2: NumPy Arrays
    # 3 → Line 3: Pandas DataFrames


# To write and read structured JSON data
    # use json.dump() and json.load()
config = {
    "model": "CNN",
    "epochs": 10,
    "learning_rate": 0.001
}

with open(sample_json, "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2)

with open(sample_json, "r", encoding="utf-8") as f:
    loaded_config = json.load(f)

print("Loaded JSON :", loaded_config, "\n")
    # Output : Loaded JSON : {'model': 'CNN', 'epochs': 10, 'learning_rate': 0.001}


# To check if a file exists and delete it safely
    # use os.path.exists() and os.remove()
for path in (sample_txt, sample_json):
    if os.path.exists(path):
        os.remove(path)
        print("Removed :", os.path.basename(path))
print()
    # Output :
    # Removed : sample_notes.txt
    # Removed : sample_config.json
