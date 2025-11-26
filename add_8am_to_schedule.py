import json
import re

SCHEDULE_FILE = 'schedule_times.json'

def load_json(file, default):
    try:
        with open(file, 'r', encoding='utf-8') as f:
            # This regex is to handle potential trailing commas in JSON files, a common issue
            content = re.sub(r',\s*([\]}])', r'\1', f.read())
            return json.loads(content)
    except FileNotFoundError:
        print(f"File {file} not found. Creating with default content.")
        save_json(file, default)
        return default
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON from {file}: {e}. Returning default content.")
        save_json(file, default)
        return default
    except Exception as e:
        print(f"An unexpected error occurred while loading {file}: {e}. Returning default content.")
        save_json(file, default)
        return default

def save_json(file, data):
    with open(file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def add_8am_if_missing():
    times = load_json(SCHEDULE_FILE, [])
    if '08:00' not in times:
        times.append('08:00')
        times.sort()
        save_json(SCHEDULE_FILE, times)
        print(f"Added '08:00' to {SCHEDULE_FILE} and sorted times.")
    else:
        print(f"'08:00' already present in {SCHEDULE_FILE}.")

if __name__ == "__main__":
    add_8am_if_missing()
