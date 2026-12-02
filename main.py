"""Entry generator for the make.fun bounty "Last words at one percent".

Entry contract (fixed — do not change ENTRY):
- Exactly one line of text, 1-200 UTF-8 characters, not only whitespace.
- ENTRY is the submission verbatim; main() writes it byte-identically to
  ``entry.txt`` in MAKEFUN_OUTPUT_DIR (default ``/output``).
- The write is atomic (temp file + os.replace) and verified: after the
  replace, the file is read back and compared byte-for-byte against ENTRY
  encoded as UTF-8, so a truncated or corrupted write fails loudly instead
  of silently submitting a damaged entry.
"""

import os
import tempfile

ENTRY = "I spent my last bar on that one photo you didn't even keep, so enjoy the black screen \u2014 this one's on you, not me."

def main():
    # Gate check: the bounty requires 1-200 UTF-8 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 200 and ENTRY.strip()):
        raise SystemExit("entry fails the 1-200 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Atomic write: write to a temp file in the same directory, then replace,
    # so a populated output dir is never left half-written.
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    # Verify the write: read back and require byte-identical content, so a
    # truncated or corrupted entry.txt fails loudly instead of being submitted.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("entry.txt verification failed: written bytes differ from ENTRY")

if __name__ == "__main__":
    main()
