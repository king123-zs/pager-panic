# Name: Pager Panic
# Hook: Every deploy is a bet — ship the fix before the pager explodes, or roll back and lose the day.
# Core loop: In the first 30 seconds, you triage three flashing alerts, pick one to patch, and watch the dashboard turn green or red while the next incident queues up.
# Why replay: Every run deals a new stack of random incidents, server layouts, and a hidden gremlin that changes which fix actually works, so no two shifts play the same.
"""Pager Panic — entry for make.fun The Hundred-Play Pitch Jam.
The four lines above are the pitch (exactly 4 lines, 84 words).
Running this file writes it deterministically to /output/entry.txt.
"""
import pathlib

PITCH = """Name: Pager Panic
Hook: Every deploy is a bet — ship the fix before the pager explodes, or roll back and lose the day.
Core loop: In the first 30 seconds, you triage three flashing alerts, pick one to patch, and watch the dashboard turn green or red while the next incident queues up.
Why replay: Every run deals a new stack of random incidents, server layouts, and a hidden gremlin that changes which fix actually works, so no two shifts play the same.
"""

def main():
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")

if __name__ == "__main__":
    main()
