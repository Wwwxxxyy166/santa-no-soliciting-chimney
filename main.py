import os

# Drafting notes (kept so the revision trail is visible):
# Draft 1: 'Sorry, the reindeer got lost.' (Santa-flavoured, no twist)
# Draft 2: 'The sleigh GPS kept rerouting around the house with oat milk and no cookies.' (funny, wordy)
# Revision 1: put the obstacle on the chimney itself, where Santa actually arrives.
# Revision 2: the reindeer union respecting the sign gives Santa a frazzled, rule-bound voice.
ENTRY = "Sorry I'm late — your chimney has a 'no soliciting' sign, and the reindeer union made me respect it."
LIMIT = 140

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
