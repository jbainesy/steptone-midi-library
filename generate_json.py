import os
import json
from pathlib import Path

# =================CONFIGURATION=================
# 1. Your GitHub Username
GITHUB_USER = "jbainesy"

# 2. Your Repository Name
REPO_NAME = "steptone-midi-library"

# 3. Main branch name (usually 'main' or 'master')
BRANCH = "main"

# 4. The FULL PATH to where GitHub Desktop cloned the folder on your computer.
# WINDOWS EXAMPLE: r"C:\Users\YourName\Documents\GitHub\steptone-midi-library"
# MAC EXAMPLE: "/Users/YourName/Documents/GitHub/steptone-midi-library"
# (On Windows, keep that little 'r' before the opening quote!)
LOCAL_REPO_PATH = r"C:\Users\JarredBaines\Documents\GitHub"
# ===============================================


# The base URL for raw files on GitHub
BASE_RAW_URL = f"https://raw.githubusercontent.com/{GITHUB_USER}/{REPO_NAME}/{BRANCH}/"
output_data = []

print(f"Scanning directory: {LOCAL_REPO_PATH}...")

# Walk through directory tree
for root, dirs, files in os.walk(LOCAL_REPO_PATH):
    for file in files:
        if file.lower().endswith(('.mid', '.midi')):
            # Get full local path
            full_local_path = os.path.join(root, file)

            # Get path relative to the repo root
            relative_path = os.path.relpath(full_local_path, LOCAL_REPO_PATH)

            # IMPORTANT: Convert Windows backslashes to forward slashes for URLs
            url_path = Path(relative_path).as_posix()

            # Generate final Raw URL
            final_url = BASE_RAW_URL + url_path

            # Determine Category based on parent folder name
            path_parts = Path(relative_path).parts
            if len(path_parts) > 1:
                # It's in a subfolder, use that as category
                category = path_parts[0]
            else:
                 category = "Uncategorized"

            # Create a readable title from filename (remove extension and underscores)
            title = os.path.splitext(file)[0].replace("_", " ").replace("-", " ").title()

            # Build the song object
            song_data = {
                "title": title,
                "filename": file,
                "category": category,
                "url": final_url
            }

            output_data.append(song_data)

# Write output file to desktop
output_filename = "midi_library.json"
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
output_file_path = os.path.join(desktop_path, output_filename)

with open(output_file_path, 'w', encoding='utf-8') as f:
    json.dump(output_data, f, indent=2)

print(f"---")
print(f"Success! Found {len(output_data)} MIDI files.")
print(f"JSON saved to your Desktop as: {output_filename}")
print("Open that file, copy the contents, and feed it to AI Studio!")