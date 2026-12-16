import os

# Name a Tiny Holiday, one line.
#
# Tournament notes, from the comedy-writer and one-liner skills:
# - Premise first: the smallest possible holiday, for the
#   day the missing sock finally turns up in the laundry.
# - Specificity is the engine: not a sock day in general,
#   but the found-the-other-sock day, a real miracle.
# - The turn adds a tiny ritual: wear the pair today,
#   because tomorrow the dryer may take one again.
# - Punch words last: move on. Forgiving the dryer is
#   the emotional work this holiday asks of everyone.
# - Economy check: name, ritual, forgiveness, closure,
#   nothing after the punchline, one line exactly.
# - Voice: official proclamation about a very small thing.

LINE = (
    "Today is National Found-the-Other-Sock Day: "
    "wear the pair, forgive the dryer, move on."
)


# Revision: dryer formally forgiven, pair worn with pride.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
