import os

LINE = "Missed standup: the elevator dropped my signal between floors 3 and 4, so three strangers got my update, and one unblocked my ticket while my team was still 'looking into it'."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
