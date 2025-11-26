import json
import re

SCHEDULE_FILE = 'schedule_times.json'

# --- Helper Functions (Ensuring they are globally accessible) ---
def load_json(file, default):
    try:
        with open(file, 'r', encoding='utf-8') as f:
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

# --- Main Logic ---
def update_schedule_to_830():
    times = load_json(SCHEDULE_FILE, [])
    
    # Remove '08:00' if it exists
    if '08:00' in times:
        times.remove('08:00')
        print(f"Removed '08:00' from {SCHEDULE_FILE}.")
    
    # Add '08:30' if it doesn't exist
    if '08:30' not in times:
        times.append('08:30')
        times.sort() # Sort after adding new time
        save_json(SCHEDULE_FILE, times)
        print(f"Added '08:30' to {SCHEDULE_FILE} and sorted times.")
    else:
        # If '08:30' already exists and '08:00' was removed, just save and sort
        times.sort()
        save_json(SCHEDULE_FILE, times)
        print(f"'08:30' already present in {SCHEDULE_FILE}. Times sorted.")

if __name__ == "__main__":
    update_schedule_to_830()