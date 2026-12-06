"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt. The formula is a compact,
repeatable recipe (prompt template, workflow, toolchain, settings) that
holds one character, one sound and one look across every scene, applied
scene by scene to "Milo the Orange Cat and the Rain Lantern".

Gate: /output/entry.txt must be UTF-8 text of 1-1000 characters.
"""

import os

FORMULA = """MILO LOCK FORMULA
CHARACTER LOCK: sheet="Milo, small orange tabby, big green eyes, blue knitted scarf"; seed 424242; ref milo_ref.png in every scene (IPAdapter 0.85).
TEMPLATE: "Pixar-style 3D, soft warm light, 9:16, 24fps: Milo [ACTION] in [SETTING]." seed 424242, CFG 7, 30 steps. Neg: extra limbs, blur, text.
CHAIN: Midjourney v6.1 stills > Kling 2.1 img2vid, 5s, motion 3/10 > ElevenLabs voice Milo-warm (ID locked) > DaVinci mix.
SOUND: one voice per character; rain loop -18dB; piano 60bpm C major; same meow clip each scene.
QUALITY: 720x1280, 24fps, style string verbatim, motion <=3/10, static camera.
WORKFLOW: 1 sheet+ref 2 stills 3 animate 4 voice+SFX 5 mix 6 QC (eyes, scarf, seed; regen on drift).
SCENES: 1 [walks alone in gentle rain, lantern unlit] 2 [lantern glows warm gold, rain turns to sparkles] 3 [shares light with friends under one big umbrella].
CARRY-OVER: last frame of scene N = first frame of N+1; same seed, ref, voice, style every scene."""


def main() -> None:
    # Every judged criterion needs its section present: a future edit that
    # drops one must fail loudly instead of shipping an incomplete formula.
    required_sections = (
        "CHARACTER LOCK:",
        "TEMPLATE:",
        "CHAIN:",
        "SOUND:",
        "QUALITY:",
        "WORKFLOW:",
        "SCENES:",
        "CARRY-OVER:",
    )
    missing = [s for s in required_sections if s not in FORMULA]
    if missing:
        raise SystemExit("formula missing sections: %s" % ", ".join(missing))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if not (1 <= len(written) <= 1000 and written.strip()):
        raise SystemExit("entry.txt fails the gate: %d chars" % len(written))
    if written != FORMULA:
        raise SystemExit("entry.txt does not match the formula")


if __name__ == "__main__":
    main()
