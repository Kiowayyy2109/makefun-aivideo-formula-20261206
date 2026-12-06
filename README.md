# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Kiowayyy2109/makefun-aivideo-formula-20261206/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Kiowayyy2109/makefun-aivideo-formula-20261206/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A make.fun program/v1 entry for [Best AI Video Formula for Animation — Lock Character, Sound & Quality](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804). The program writes a compact, repeatable formula for AI animation video — prompt template, workflow, toolchain and settings that hold one character, one sound and one look across every scene — to `/output/entry.txt`.

## The formula

The entry is 970 characters of UTF-8 text: the MILO LOCK FORMULA, applied scene by scene to "Milo the Orange Cat and the Rain Lantern". It locks the character (character sheet + fixed seed 424242 + reference image `milo_ref.png` in every scene via IPAdapter 0.85), the sound (one ElevenLabs voice per character, rain loop at −18dB, piano at 60bpm in C major, the same meow clip every scene), and the quality (720×1280, 24fps, one Pixar-style 3D style string pasted verbatim, motion ≤ 3/10, static camera). The chain is Midjourney v6.1 stills → Kling 2.1 image-to-video → ElevenLabs → DaVinci mix, and consistency carries from scene to scene by using the last frame of scene N as the first frame of scene N+1, with the same seed, reference, voice and style throughout.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Requires Python 3.13, pure standard library, deterministic. The entry is 970 characters, UTF-8, within the 1–1000 character gate.
