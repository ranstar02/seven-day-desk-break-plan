"""Seven-Day Desk-Break Plan.

Writes a short, gentle 7-day desk-break plan for office workers to
/output/entry.txt (or ./output/entry.txt if /output is not writable).
Stdlib only, no network, no secrets.
"""

import os

PLAN = """7-DAY DESK-BREAK PLAN (5 min/day, no equipment)
Stop if it hurts.
Day 1 - Neck, 10:30. Neck rolls, 4 each way. Ear to shoulder 15s a side. Eyes: gaze far 20s. Sit tall. Breathe x4 slowly.
Day 2 - Shoulders, after lunch. Shoulder rolls x10 each way. Shrug, hold 5s, x5. Eyes: slow blinks x10. Shoulders back, down. Breathe x4 slowly.
Day 3 - Lower back, 15:00. Seated twist, hold 15s a side. Seated fold, hold 20s. Eyes: closed 20s. Sit tall. Breathe x4 slowly.
Day 4 - Eyes, 11:00. Far 20s, near 10s, x3. Slow blinks x10. Eyes closed 20s. Screen at eye level. Breathe x4 slowly.
Day 5 - Wrists, 14:00. Wrist circles, 10 each way. Palms together 15s. Eyes: gaze far 20s. Wrists straight. Breathe x4 slowly.
Day 6 - Posture, 09:30. Chin tucks, hold 5s, x8. Hands behind back, hold 15s. Eyes: gaze far 20s. Sit tall. Breathe x4 slowly.
Day 7 - Full reset, 16:00. Best stretch from Days 1-6, 60s. Neck rolls, 4 each way. Eyes: closed 20s, far gaze 20s. Sit tall. Breathe x6 slowly.
"""


def main():
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(PLAN)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(PLAN)
    print("Wrote {} ({} characters)".format(path, len(PLAN)))


if __name__ == "__main__":
    main()
