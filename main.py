import os

LINE = "Sorry I missed standup, the elevator ate my signal between floors 3 and 4, so I gave my update to three strangers, and one offered to unblock my ticket."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
