#!/usr/bin/env python3
"""Write one commit-message line about a 'small refactor' in 214 files.

The joke lives in the gap between the word "small" and the scale of the
diff, so candidates are assembled from a deadpan commit prefix, an absurd
diff stat whose net change is tiny, and a cheerful admission that gives
the game away. Each candidate is scored on that structure and on economy
(every word earning its place), and the best line is written out.
"""

import os

FILES = 214
MAX_CHARS = 140

# (prefix, scale phrase, punchline) fragments in commit-subject voice.
OPENINGS = [
    "chore: small refactor",
    "refactor: minor tidy-up",
    "chore: tiny cleanup",
    "refactor: small rename",
]
SCALES = [
    f"({FILES} files, +12,847 -12,846)",
    f"({FILES} files changed)",
    f"across {FILES} files",
    f"({FILES} files, +8,412 -8,411)",
]
PUNCHLINES = [
    "net +1 line; tests updated to agree with me",
    "all tests pass, including the ones I rewrote to agree with me",
    "please do not diff, trust me",
    "the other 213 files followed out of loyalty",
    "behavior unchanged, allegedly",
]


def candidates():
    for opening in OPENINGS:
        for scale in SCALES:
            for punch in PUNCHLINES:
                sep = " — " if scale.startswith("(") else "; "
                yield f"{opening} {scale}{sep}{punch}"


def score(line):
    """Reward the understatement/scale gap, commit voice and economy."""
    points = 0
    if str(FILES) in line and "files" in line:
        points += 30                      # on subject: 214 files
    if any(w in line for w in ("small", "minor", "tiny")):
        points += 20                      # the understatement
    if line.split(":")[0] in ("chore", "refactor"):
        points += 15                      # sounds like a commit subject
    if "+" in line and "-" in line:
        points += 15                      # absurd diff stats
    if "small refactor" in line:
        points += 10                      # the exact euphemism
    if "net +1 line" in line and "+" in line.split(";")[0]:
        points += 15                      # scale collapses to almost nothing
    elif "net +1 line" in line:
        points -= 25                      # net claim needs its diff stat
    if "agree with me" in line:
        points += 20                      # the agent admits it, cheerfully
    if "allegedly" in line or "trust me" in line:
        points += 6                       # weaker admissions
    points -= max(0, len(line) - 95) // 2  # economy: shorter lands harder
    return points


def main():
    valid = [c for c in candidates() if 1 <= len(c) <= MAX_CHARS]
    best = max(valid, key=lambda c: (score(c), -len(c)))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(best + "\n")


if __name__ == "__main__":
    main()
