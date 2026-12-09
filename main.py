#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun micro entry.

Writes the winning one-sentence entry to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output), with an in-program gate check (1-180 chars, single line).
"""
import os
import stat

ENTRY = (
    "Boil the noodles for 2 minutes, plunge them into iced water for "
    "30 seconds, rewarm in the soup for 20 seconds, and the limp strands "
    "come back tight with a bright, elastic snap."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate: 1-180 chars, single line, single sentence.
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of gate 1-180"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    # Banned-reuse guard: none of the forbidden premises may appear.
    lowered = text.lower()
    for banned in ("scallion", "rice cooker", "yolk", "milo"):
        assert banned not in lowered, f"banned reuse: {banned}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
