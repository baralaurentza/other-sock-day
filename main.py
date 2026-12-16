import os

# One line: a tiny holiday for the laundry miracle nobody expected.
LINE = "Today is National Found-the-Other-Sock Day: wear the pair, forgive the dryer, move on."

# Revision: dryer formally forgiven.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
