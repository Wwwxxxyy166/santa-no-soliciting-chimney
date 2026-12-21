import os

# Drafting notes
# Santa needs a late-delivery excuse with bureaucracy.
# A no-soliciting sign on a chimney is visual.
# Draft one blamed weather; too ordinary.
# Revision: add the reindeer union as enforcer.
# Union rules make Santa powerless, which is funny.
# "Made me respect it" gives Santa a shrug.
# I opened with an apology for the late arrival.
# Quotes around the sign make it readable fast.
# Trimmed to fit the limit without losing beats.
# Final line has setup, obstacle, and punchline.
# Checked apostrophes render as plain text.
# Design: single-line entry, no decoration.
# Final check: asserts confirm length and one line.

ENTRY = "Sorry I'm late — your chimney has a 'no soliciting' sign, and the reindeer union made me respect it."
LIMIT = 140

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
