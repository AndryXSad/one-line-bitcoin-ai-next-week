"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy sentence to /output/entry.txt: the funniest and
boldest prediction for what Bitcoin and AI agents do next week.

Design: the judge weighs, in order, on-subject, boldness, funniness,
punchiness and clarity. The line therefore commits to specific numbers
(Bitcoin past $120,000, then a crash to $80,000) instead of a vague mood,
and earns its laugh from a deadpan twist (the agents discover they were
only ever trading with themselves) rather than a pun. One idea, one
sentence, readable in a single pass.

The program is fully deterministic: it writes the same fixed line on
every run, uses only the Python standard library, makes no network calls
and reads no files outside its own repository.
"""

import os
import sys

# The entry: one sentence, 160 characters, UTF-8 plain text.
ENTRY = (
    "Next week AI agents push Bitcoin past $120,000 by outbidding each "
    "other, then crash it to $80,000 when they realize they were only "
    "ever trading with themselves."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
