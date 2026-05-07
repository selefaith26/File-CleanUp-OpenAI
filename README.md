# File Cleanup Tool — Powered by Groq AI API
## Privacy and Emerging Topics in Security Assignment
### Grand Canyon University
#### Ortasele Aisuan
---

## Overview

This tool uses the Groq AI API to analyze files in your Downloads folder,
identify files older than 60 days, get an AI-powered recommendation on
whether they should be cleaned up, and move them to a ToDelete folder
for review before permanent deletion.

Rather than blindly moving every old file, the AI reads the file names,
ages, and sizes and provides context-aware recommendations, flagging
files that look important such as documents or assignments that should
be kept versus files that are safe to remove.

---

## Files Included

| File | Purpose |
|---|---|
| file_cleanup.py | Main program — run this |
| README.md | This file |

---

## Requirements

**Step 1 — Install the Groq library:**
```
pip install groq
```

**Step 2 — Get your free Groq API key:**
1. Go to https://console.groq.com
2. Sign up with your email — no credit card needed
3. Click API Keys and create a new key
4. Copy the key

**Step 3 — Add your API key to the code:**
Open file_cleanup.py and find this line:
```
API_KEY = "YOUR_API_KEY_HERE"
```
Replace YOUR_API_KEY_HERE with your actual Groq key.

(For privacy purposes, my personal API Key has been removed but is shown for educational purposes within the demo video)
---

## How to Run

```
python file_cleanup.py
```

The program will:
1. Scan your Downloads folder for the 4 oldest files older than 60 days (4 files can be modified within the code to your liking)
2. Display the list with file name, age, and size
3. Send the list to Groq AI for analysis and recommendation
4. Ask you to confirm before moving anything
5. Move confirmed files to a ToDelete folder inside Downloads
6. Print a summary of what was moved

---

## What the Output Looks Like

```
  FILE CLEANUP TOOL — Powered by Groq AI API
  ----------

  Groq library   : READY
  Downloads path : C:\Users\...\Downloads
  Delete folder  : C:\Users\...\Downloads\ToDelete
  Age threshold  : 60 days

  Scanning Downloads folder for files older than 60 days...
  Found 4 file(s) to review.

  Files older than 60 days in Downloads:
  File                                     Age       Size
  old_report_draft.txt                      75d    0.13 KB
  meeting_notes_jan.txt                     75d    0.13 KB
  temp_data_export.txt                      75d    0.12 KB
  budget_draft_v1.txt                       75d    0.12 KB

  Sending file list to Groq AI for analysis...
  ----------
  AI Recommendation:
  [AI response appears here]

  Ready to move 4 file(s) to ToDelete
  Do you want to move these files? (yes/no):
```

---

## Important Notes

- Files are MOVED to ToDelete, not permanently deleted
- Always review the ToDelete folder before emptying it
- The program will never delete files without your confirmation
- Your API key should be kept private and never shared publicly

---

## How the AI Is Used

The Groq API receives the list of old files including their names, ages,
and sizes. It uses Meta's Llama large language model to analyze the list
and returns a recommendation on whether the files should be cleaned up,
flags any file types that might be worth keeping such as resumes or
legal documents, and provides a general summary of what was found.
The AI recommendation informs the decision but the user always makes
the final choice by typing yes or no.

---

## Academic References

Groq. (n.d.). Groq API documentation.
    https://console.groq.com/docs

Meta AI. (2024). Llama 3: Open foundation and fine-tuned chat models.
    https://ai.meta.com/llama

Pfleeger, C., Lawrence Pfleeger, S., & Coles-Kemp, L. (2024).
    Security in computing (6th ed.). Pearson.

Stallings, W. (2020). Computer security: Principles and practice
    (4th ed.). Pearson.
    https://lopes.idm.oclc.org/login?url=https://www.pearson.com/en-us/
    subject-catalog/p/computer-security-principles-and-practice/P200000003293
