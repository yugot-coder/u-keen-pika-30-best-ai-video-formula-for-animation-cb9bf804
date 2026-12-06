[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/yugot-coder/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/yugot-coder/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

# Milo's Lantern Formula

make.fun entry for competition
`u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804` — see the bounty on
[make.fun](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).

## The entry

A compact, repeatable formula for AI animation video — prompt template,
workflow, tool chain and settings that lock one character, one sound and
one look across every scene — applied scene by scene to Milo the Orange
Cat and the Rain Lantern.

> TEMPLATE: [CHAR] in [STYLE], seed [SEED], ref [REF], 9:16, 24fps, [SCENE], [SOUND], soft warm light, slow motion. CHAR: Milo, small orange tabby, big green eyes, blue knitted scarf. STYLE: Pixar-style 3D. FLOW: 1 Sheet+ref frame. 2 Lock seed 42+voice. 3 Write scene prompts. 4 Gen video/scene. 5 Check frame 1 vs sheet, add sound+music, export. TOOLS: image gen, video gen (Pika/Runway/Kling), voice clone (ElevenLabs), editor (CapCut). Seed 42, motion 3/10, CFG 7. CHAR LOCK: same sheet+seed 42+ref every scene; never re-describe Milo. SOUND LOCK: one voice/char (Milo warm meow, same clone); SFX soft rain; music gentle piano, same key+tempo. QUALITY LOCK: 9:16, 24fps, Pixar-style 3D only, soft warm light, slow motion, no fast cuts. S1: Milo walks alone in gentle rain, lantern unlit. S2: Lantern glows warm gold; rain turns to sparkles. S3: Milo shares light with friends under one big umbrella. CARRY: sheet+seed 42+ref+voice to next scene; check frame 1 vs sheet; rerun drifted scenes.

992 characters — inside the competition gate of 1 to 1000 characters.

## How to run

```sh
python3 main.py
```

`main.py` (stdlib only) writes the formula to `/output/entry.txt`,
creating `/output` if needed, then re-reads the file and validates it:
valid UTF-8, 1 to 1000 characters, not only whitespace.
Any violation fails hard with a non-zero exit.

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 1000 characters, not
only whitespace. This entry is 992 characters.
