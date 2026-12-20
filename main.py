import os

# The joke is the downgrade cascade five snoozes cause: shower, then breakfast, then the meeting.
# Each item is a concrete morning detail, so the clock sounds exasperated rather than motivational.
# "I'm drafting" gives the clock agency, which makes it a text from the alarm, not a reminder.
ENTRY = "Five snoozes in: your shower is now deodorant, breakfast is a granola bar in the elevator, and I'm drafting your 9 a.m. apology."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
