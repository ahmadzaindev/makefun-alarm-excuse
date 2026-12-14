"""The Funniest One-Line Excuse: Your Alarm Clock Speaks.

Gate: entry.txt 1-200 chars. Judge: alarm clock's own voice excusing
not waking its owner, funny first read, sharp twist, concrete detail.
"""

import os

LIMIT = 200

CANDIDATES = [
    "I am an alarm clock and I tried my best to wake you up today.",
    "I rang at 7, you snoozed me nine times, then threw me across the room — congratulations, I'm awake, employed, and filing for distance.",
    "I didn't fail to wake you; I watched you negotiate with the snooze button like it owed you money.",
    "My batteries died at 6:59, one minute before your 7 a.m. dread — even I needed a personal day.",
    "You set me for 7, hit snooze till 8, and blamed me at 9: I am a clock, not your life coach.",
]

# Clock's own voice, concrete snooze detail, twist on the last word.
DETAIL = ["rang at 7", "snoozed me nine times", "threw me across the room",
          "batteries died", "snooze button", "life coach"]
TWIST = ["filing for distance", "owed you money", "personal day", "life coach"]
BAD = ["tried my best"]


def score(text):
    low = text.lower()
    points = 0
    points += 5 * sum(w in low for w in DETAIL)
    points += 8 * sum(low.rstrip(".").endswith(w) for w in TWIST)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:
        points -= 1000
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  {cand}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best, "gate: exactly one line"
    assert "snoozed me nine times" in best, "gate: clock-voice detail"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
