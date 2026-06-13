import os
import time

# Folder to monitor
MONITOR_FOLDER = "C:\\Users\\gideo\\Desktop\\test_folder"

# Store initial file states
files_snapshot = {}

def get_files_state(folder):
    state = {}

    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)

        if os.path.isfile(filepath):
            state[filename] = os.path.getmtime(filepath)

    return state

print("=" * 50)
print("FILE INTEGRITY MONITOR")
print("=" * 50)

files_snapshot = get_files_state(MONITOR_FOLDER)

while True:

    current_snapshot = get_files_state(MONITOR_FOLDER)

    # Detect new files
    for file in current_snapshot:
        if file not in files_snapshot:
            print(f"[INFO] New file detected: {file}")

    # Detect modified files
    for file in current_snapshot:
        if file in files_snapshot:
            if current_snapshot[file] != files_snapshot[file]:
                print(f"[WARNING] File modified: {file}")

    # Detect deleted files
    for file in files_snapshot:
        if file not in current_snapshot:
            print(f"[ALERT] File deleted: {file}")

    files_snapshot = current_snapshot

    time.sleep(5)