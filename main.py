import os

# Famous Last Words Before Prod Breaks: one line, at most 140 characters.
LINE = "Don't worry, I made the migration idempotent: run it twice and it deletes the table only once."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
