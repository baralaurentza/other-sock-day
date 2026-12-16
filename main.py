import os
LINE = 'Today is National Found-the-Other-Sock Day: wear the pair, forgive the dryer, move on.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
# Revision: dryer forgiven.
