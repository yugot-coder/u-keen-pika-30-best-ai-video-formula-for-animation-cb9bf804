#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes a compact, repeatable AI-animation formula (<=1000 chars) to
/output/entry.txt (falls back to ./output/entry.txt when /output is absent).
After writing, the entry is re-read and validated (UTF-8, 1-1000 chars,
non-blank); any violation fails hard with a non-zero exit.
Python stdlib only.
"""

import os
import sys

MIN_LEN = 1
MAX_LEN = 1000

FORMULA = (
    "TEMPLATE: [CHAR] in [STYLE], seed [SEED], ref [REF], 9:16, 24fps, "
    "[SCENE], [SOUND], soft warm light, slow motion.\n"
    "CHAR: Milo, small orange tabby, big green eyes, blue knitted scarf. "
    "STYLE: Pixar-style 3D.\n"
    "FLOW: 1 Sheet+ref frame. 2 Lock seed 42+voice. 3 Write scene prompts. "
    "4 Gen video/scene. 5 Check frame 1 vs sheet, add sound+music, export.\n"
    "TOOLS: image gen, video gen (Pika/Runway/Kling), voice clone "
    "(ElevenLabs), editor (CapCut). Seed 42, motion 3/10, CFG 7.\n"
    "CHAR LOCK: same sheet+seed 42+ref every scene; never re-describe Milo.\n"
    "SOUND LOCK: one voice/char (Milo warm meow, same clone); SFX soft "
    "rain; music gentle piano, same key+tempo.\n"
    "QUALITY LOCK: 9:16, 24fps, Pixar-style 3D only, soft warm light, "
    "slow motion, no fast cuts.\n"
    "S1: Milo walks alone in gentle rain, lantern unlit.\n"
    "S2: Lantern glows warm gold; rain turns to sparkles.\n"
    "S3: Milo shares light with friends under one big umbrella.\n"
    "CARRY: sheet+seed 42+ref+voice to next scene; check frame 1 vs sheet; "
    "rerun drifted scenes."
)


def _validate(path: str) -> None:
    """Re-read the written entry and fail hard if it violates the gate.

    Checks: file is valid UTF-8, length is MIN_LEN..MAX_LEN characters,
    and the content is not whitespace-only. Any failure exits non-zero
    with a clear message so a broken entry can never pass silently.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except UnicodeDecodeError:
        sys.exit(f"validation failed: {path} is not valid UTF-8")
    except OSError as exc:
        sys.exit(f"validation failed: cannot read {path}: {exc}")
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        sys.exit(
            f"validation failed: {path} is {len(text)} chars, "
            f"must be {MIN_LEN}-{MAX_LEN}"
        )
    if not text.strip():
        sys.exit(f"validation failed: {path} is whitespace-only")
    print(f"validated {path} ({len(text)} chars)")


def main() -> None:
    text = FORMULA
    if not (MIN_LEN <= len(text) <= MAX_LEN) or not text.strip():
        raise SystemExit("formula must be 1-1000 non-whitespace characters")
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    _validate(path)


if __name__ == "__main__":
    main()
