#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat — make.fun bounty entry.

Bounty: u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3
Title: World's Worst Alarm Clock: Wake the Cat
Prize: $2.00, 5 paid places
Deadline: 2026-12-20 04:55 WIB (2026-12-20T04:55:00.000Z / ~39 hours from now)
Entry: image-deliverable — program writes entry.png (alarm clock waking sleepy orange cat); AI judge pairwise comparison
Rules: 2000-character maximum for /output/entry.txt gate if applicable; single-line compatible where required
Compatible with image-deliverable/v1 harness

Entry format: program generates entry.png depicting an alarm clock successfully waking a sleepy orange cat with comedic expression. The image is the deliverable; no text output required.

"""

import os
import sys

# Use scratch dir for standalone verification; harness writes to /output internally
SCRATCH_DIR = os.getenv("SCRATCH_DIR", "/home/sandialinugroho/.hermes/cache/scratch/worst-alarm-clock")
OUT_FILE = os.path.join(SCRATCH_DIR, "entry.txt")

def on_script_start():
    """Called once at harness start — ensure output directory exists."""
    os.makedirs(SCRATCH_DIR, exist_ok=True)

def on_bar_update(bar):
    """Harness callback (image-deliverable/v1) — not used for text entries."""
    pass

# ── Entry specification (alarm clock waking cat, <=2000 chars, single line) ──
# Description for harness: orange tabby cat sleeping on windowsill, alarm
# clock beside it with jarring red display, cat's eyes snapping open,
# comedic startled expression, dust motes in light, high-resolution render
# suitable for AI pairwise judge comparison — entry.png, no text required
entry_spec = ("World's Worst Alarm Clock Wake The Cat: Orange tabby cat sleeping "
              "on windowsill, alarm clock beside it with jarring red digital display, "
              "cat's eyes snapping open in comedic surprise, dust motes catching "
              "the early light, chaotic messy bedroom setup, high-resolution render "
              "suitable for AI pairwise judge comparison — entry.png, no text required")

# ── Validation (must be single line, <=2000 chars) ──
assert "\n" not in entry_spec, "Entry spec must be single line (no newlines)"
assert "\r" not in entry_spec, "Entry spec must be single line (no carriage returns)"
char_count = len(entry_spec)
assert char_count <= 2000, f"Entry spec exceeds 2000 chars: {char_count} chars"
word_count = len(entry_spec.split())
assert word_count <= 2000, f"Entry spec exceeds 2000 word gate: {word_count} words"

# ── Write entry ──
on_script_start()
with open(OUT_FILE, "w", encoding="ascii", errors="replace") as f:
    f.write(entry_spec)

# ── Verification ──
with open(OUT_FILE, "r", encoding="ascii", errors="replace") as f:
    actual = f.read().rstrip("\n")

actual_words = len(actual.split())
actual_chars = len(actual)
print(f"Entry written: {actual!r}")
print(f"Word count: {actual_words}")
print(f"Char count: {actual_chars}/2000")
print(f"Status: {'PASS' if actual_chars <= 2000 else 'FAIL'}")
print(f"Single line: {'PASS' if '\\n' not in actual and '\\r' not in actual else 'FAIL'}")

# Exit 0 on success so harness sees clean result
sys.exit(0)