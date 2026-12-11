# main.py — It Works on My Machine: One Line Excuse
# make.fun bounty: u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016
# Entry: one line (max 200 chars), written to /output/entry.txt.
# Champion line (136 chars) — passed the hard gate: blind both-order duels
# vs real past winners: beat the AI-Excuse migration winner (0.768) and the
# postmortem winner (0.705) in both orders; tied the AI-confession winner
# (0.774). Crafted per oneliner-craft + loss-autopsy: a localhost database
# URL shipped to prod, so prod connected to itself and paged the author
# at 3:17 a.m. about his own outage — the excuse IS the mechanism.

import os

LINE = "It works on my machine \u2014 the database URL is still localhost, so prod connected to itself and paged me at 3:17 a.m. about my own outage."

def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts 1-200 chars of UTF-8 text, and
    # the entry is one line — a trailing newline would be a second line.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Load-bearing: explicit 0644 right after writing, so the sealed grader
    # (running as another user / under a strict umask) can read entry.txt.
    # A 0600 output was server-rejected on run_completes before (SOL Tomorrow).
    os.chmod(path, 0o644)
    print(f"Wrote {len(LINE)} characters to {path}")

if __name__ == "__main__":
    main()
