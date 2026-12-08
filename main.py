# Best AI Shorts Formula entry (Python 3.13, standard library only).
#
# Writes one fixed text — a compact, repeatable formula for AI Shorts that
# locks hook, caption and retention, applied beat by beat to the example
# Short "I Let My AI Farm a Testnet While I Slept" — to /output/entry.txt.
# The gate takes UTF-8 text of 1 to 280 characters, not only white space,
# and the judge reads exactly the bytes written, so write no character you
# do not mean to show. The program runs twice with no network, and both
# runs must write the same bytes.
#
# How the grader runs it: `python3 -P -s /bot/main.py`, on Python 3.13, with
# nothing installed.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

TEXT = (
    "HOOK 0-2s: alarm 6:00; VO 'My AI farmed while I slept-how much?' "
    "CAPS: word-by-word, Anton Bold, yellow $/time, low 3rd. "
    "BEATS 2-8 balance jump; 8-20 log 02:00/03:30/05:00 1 line ea; 20-25 fail; "
    "25-30 payoff+'Tomorrow: did it sell?' "
    "TOOLS: ChatGPT/ElevenLabs/CapCut, 9:16 30fps"
)

# Bytes, not text mode: text mode would write the platform's line ends and its default encoding.
# The gate takes 1 to 280 characters: fail loudly here rather than ship an
# entry the scorer would refuse.
assert 1 <= len(TEXT) <= 280, "entry text outside the 1-280 character gate"
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "wb") as f:
    f.write(TEXT.encode("utf-8"))
