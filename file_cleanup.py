"""
File Cleanup Tool Using Groq AI API
Privacy and Emerging Topics in Security Assignment
"""

import os
import shutil
import datetime
from pathlib import Path

# Groq uses the same OpenAI-compatible format
try:
    from groq import Groq
    GROQ_AVAILABLE = True
except ImportError:
    GROQ_AVAILABLE = False
    print("[!] groq not installed. Run: pip install groq")

# Replace YOUR_API_KEY_HERE with your Groq API key
# Get one free at: https://console.groq.com

API_KEY          = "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"
DAYS_THRESHOLD   = 60
DOWNLOADS_FOLDER = Path.home() / "Downloads"
DELETE_FOLDER    = Path.home() / "Downloads" / "ToDelete"


def get_old_files(folder, days):
    """
    Scan the Downloads folder and return the 4 oldest files
    older than the specified number of days.
    """
    old_files = []
    cutoff = datetime.datetime.now() - datetime.timedelta(days=days)

    if not folder.exists():
        print(f"[!] Folder not found: {folder}")
        return old_files

    for file in folder.iterdir():
        # Skip the ToDelete folder and hidden files
        if file.is_dir() or file.name.startswith("."):
            continue
        try:
            modified_time = datetime.datetime.fromtimestamp(file.stat().st_mtime)
            age_days = (datetime.datetime.now() - modified_time).days
            if modified_time < cutoff:
                old_files.append({
                    "name":     file.name,
                    "path":     file,
                    "age_days": age_days,
                    "size_kb":  round(file.stat().st_size / 1024, 2),
                })
        except Exception as e:
            print(f"[!] Could not read {file.name}: {e}")

    # Sort alphabetically and return only the first 4
    return sorted(old_files, key=lambda x: x["name"])[:4]


def ask_groq(files):
    """
    Send the list of old files to Groq AI and ask for a
    recommendation on whether they should be moved to the delete folder.
    Returns the AI response as a string.
    """
    if not GROQ_AVAILABLE:
        return "[!] groq not installed. Run: pip install groq"

    if API_KEY == "YOUR_API_KEY_HERE":
        return "[!] Please set your Groq API key in the configuration section."

    client = Groq(api_key=API_KEY)

    file_list = "\n".join([
        f"- {f['name']} (age: {f['age_days']} days, size: {f['size_kb']} KB)"
        for f in files
    ])

    prompt = f"""
You are a file management assistant helping to clean up a Downloads folder.

The following files are older than {DAYS_THRESHOLD} days and may no longer be needed:

{file_list}

Please analyze this list and provide:
1. A brief recommendation on whether these files should be moved to a delete folder
2. Any file types that should be kept such as important documents or legal files
3. A general summary of what was found

Keep your response concise and practical.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a helpful file management and security assistant."},
                {"role": "user",   "content": prompt}
            ],
            max_tokens=500,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"[!] Groq API error: {e}"


def move_files(files, destination):
    """
    Move the list of files to the destination folder.
    Creates the destination folder if it does not exist.
    """
    destination.mkdir(parents=True, exist_ok=True)
    moved   = []
    skipped = []

    for f in files:
        src  = f["path"]
        dest = destination / f["name"]
        try:
            shutil.move(str(src), str(dest))
            moved.append(f["name"])
        except Exception as e:
            skipped.append((f["name"], str(e)))

    return moved, skipped


def print_file_list(files):
    """Display the list of files found."""
    print(f"\n  Files older than {DAYS_THRESHOLD} days in Downloads:\n")
    print(f"  {'File':<40} {'Age':>8} {'Size':>10}")
    print(f"  {'─'*60}")
    for f in files:
        name = f["name"][:38]
        print(f"  {name:<40} {str(f['age_days']) + 'd':>8} {str(f['size_kb']) + ' KB':>10}")
    print()


def main():
    print("\n  FILE CLEANUP TOOL — Powered by Groq AI API")
    print("  Privacy and Emerging Topics in Security Assignment")
    print("  ----------\n")

    print(f"  Groq library   : {'READY' if GROQ_AVAILABLE else 'NOT INSTALLED'}")
    print(f"  Downloads path : {DOWNLOADS_FOLDER}")
    print(f"  Delete folder  : {DELETE_FOLDER}")
    print(f"  Age threshold  : {DAYS_THRESHOLD} days")
    print(f"  ----------\n")

    print(f"  Scanning Downloads folder for files older than {DAYS_THRESHOLD} days...")
    old_files = get_old_files(DOWNLOADS_FOLDER, DAYS_THRESHOLD)

    if not old_files:
        print(f"\n  No files older than {DAYS_THRESHOLD} days found in Downloads.")
        print("  Your Downloads folder is already clean.\n")
        return

    print(f"  Found {len(old_files)} file(s) to review.")
    print_file_list(old_files)

    print("  Sending file list to Groq AI for analysis...")
    print("  ----------")
    ai_response = ask_groq(old_files)
    print(f"\n  AI Recommendation:\n")
    for line in ai_response.strip().split("\n"):
        print(f"  {line}")
    print()

    print("  ----------")
    print(f"  Ready to move {len(old_files)} file(s) to: {DELETE_FOLDER}")
    print()
    confirm = input("  Do you want to move these files to ToDelete? (yes/no): ").strip().lower()

    if confirm != "yes":
        print("\n  Operation cancelled. No files were moved.\n")
        return

    print("\n  Moving files...")
    moved, skipped = move_files(old_files, DELETE_FOLDER)

    print(f"\n  ----------")
    print(f"  SUMMARY")
    print(f"  ----------")
    print(f"  Files moved    : {len(moved)}")
    print(f"  Files skipped  : {len(skipped)}")
    print(f"  Destination    : {DELETE_FOLDER}")

    if moved:
        print(f"\n  Moved files:")
        for name in moved:
            print(f"    [+] {name}")

    if skipped:
        print(f"\n  Skipped files:")
        for name, reason in skipped:
            print(f"    [!] {name} — {reason}")

    print(f"\n  Done. Files are in the ToDelete folder.")
    print(f"  Review them before permanently deleting.\n")


if __name__ == "__main__":
    main()