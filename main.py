"""Entry generator for the make.fun bounty "Last words at one percent".

Entry contract (fixed — do not change ENTRY):
- Exactly one line of text, 1-200 UTF-8 characters, not only whitespace.
- ENTRY is the submission verbatim; main() writes it byte-identically to
  ``entry.txt`` in MAKEFUN_OUTPUT_DIR (default ``/output``).
- The write is a plain open/write, the pattern used by prior entries that
  graded fine on the server: validate, makedirs, open(path, "w"),
  f.write(ENTRY), return 0. The previous atomic temp-file + os.replace +
  read-back verification pattern is removed — it is suspected of tripping
  the server sandbox (two instant ~130ms dev-grade failures).
"""

import os

ENTRY = "I spent my last bar on that one photo you didn't even keep, so enjoy the black screen \u2014 this one's on you, not me."

def main():
    # Gate check: the bounty requires 1-200 UTF-8 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 200 and ENTRY.strip()):
        raise SystemExit("entry fails the 1-200 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0

if __name__ == "__main__":
    main()
