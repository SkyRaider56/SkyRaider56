#!/usr/bin/env python3
"""Re-render the PortSwigger Academy progress block in README.md.

Inputs come from environment variables (never interpolated into shell),
are validated as bounded integers, and only the text between the
PORTSWIGGER markers is replaced.
"""
import datetime
import os
import re
import sys

README = "README.md"
START, END = "<!-- PORTSWIGGER:START -->", "<!-- PORTSWIGGER:END -->"

# Totals as shown on the PortSwigger dashboard. Update if PortSwigger adds labs.
LEVELS = [("🟢 Apprentice", "APPRENTICE", 64),
          ("🔵 Practitioner", "PRACTITIONER", 174),
          ("🟣 Expert", "EXPERT", 41)]
EXAM = [("Practitioner labs (all topics)", "EXAM_ALL_TOPICS", 23),
        ("Specific labs", "EXAM_SPECIFIC", 8),
        ("Mystery labs", "EXAM_MYSTERY", 5),
        ("Practice exam", "EXAM_PRACTICE", 1)]
RANKS = {"Newbie", "Apprentice", "Practitioner", "Expert"}


def num(var: str, limit: int) -> int:
    raw = os.environ.get(var, "0").strip() or "0"
    if not raw.isdigit() or int(raw) > limit:
        sys.exit(f"{var} must be an integer between 0 and {limit}, got {raw!r}")
    return int(raw)


def bar(done: int, total: int, width: int = 20) -> str:
    filled = round(width * done / total)
    return "█" * filled + "░" * (width - filled)


def pct(done: int, total: int) -> str:
    return f"{round(100 * done / total)}%"


def render() -> str:
    rank = os.environ.get("RANK", "Newbie").strip()
    if rank not in RANKS:
        sys.exit(f"RANK must be one of {sorted(RANKS)}, got {rank!r}")
    today = datetime.date.today().isoformat()

    rows, done_sum, total_sum = [], 0, 0
    for label, var, total in LEVELS:
        done = num(var, total)
        done_sum, total_sum = done_sum + done, total_sum + total
        rows.append(f"| {label} | `{bar(done, total)}` {pct(done, total)} | {done} / {total} |")
    rows.append(f"| **Total** | `{bar(done_sum, total_sum)}` {pct(done_sum, total_sum)} "
                f"| **{done_sum} / {total_sum}** |")

    exam = [(label, num(var, total), total) for label, var, total in EXAM]
    ready = all(d == t for _, d, t in exam)

    return "\n".join([
        START,
        "## 🧪 PortSwigger Web Security Academy",
        "",
        f"Road to **Burp Suite Certified Practitioner**. Level: **{rank}**, updated {today}.",
        "",
        "| Level | Progress | Labs |",
        "| --- | --- | --- |",
        *rows,
        "",
        f"**BSCP exam readiness:** {'✅ ready' if ready else 'not ready yet'}",
        "",
        "| " + " | ".join(label for label, _, _ in exam) + " |",
        "| " + " | ".join("---" for _ in exam) + " |",
        "| " + " | ".join(f"{d} / {t}" for _, d, t in exam) + " |",
        END,
    ])


def main() -> None:
    text = open(README, encoding="utf-8").read()
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        sys.exit("PortSwigger markers not found in README.md")
    new = pattern.sub(lambda _: render(), text, count=1)
    open(README, "w", encoding="utf-8").write(new)
    print("changed" if new != text else "unchanged")


if __name__ == "__main__":
    main()
