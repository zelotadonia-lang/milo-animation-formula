"""Milo Animation Formula entry.

Writes the scene-locked animation formula for "Milo the Orange Cat
and the Rain Lantern" to /output/entry.txt (one UTF-8 text, 983 chars).
Deterministic: no input, no network, no randomness.

Why the protocol locks instead of describing: a text-only character
line drifts from scene to scene, so the entry pins one reference
still (seed 4471, weight 1.0) and forces every later still to use it;
sound is mixed once and reused five times for the same reason. The
gate at the end rejects any scene whose frozen frame no longer
matches the reference still.
"""

ENTRY = (
    "SCENE-LOCK PROTOCOL: MILO THE ORANGE CAT AND THE RAIN LANTERN. "
    "STEP 1: one Milo reference still, Midjourney v7, seed 4471: "
    '"Milo, a small orange tabby with a cream belly, one folded left ear, '
    'green eyes, red scarf." '
    "Every later still uses it as character reference, weight 1.0, never text-only. "
    "STEP 2: five keyframes, same seed, 16:9: S1 rainy street under an awning; "
    "S2 alley following the lantern glow; S3 lantern shop 35mm close-up on wet fur; "
    "S4 Milo touching the lantern; S5 windowsill with rain on glass. "
    "STEP 3: Kling 2.1 image-to-video, creativity 0.3, 5s clips, 24fps: "
    "S1 dolly-in, S2 low tracking, S3 close-up, S4 static wide 4s, S5 pull back. "
    "STEP 4: sound, mixed once, used five times: rain loop -18 LUFS, lantern hum "
    "120Hz sine, music box D minor 72bpm, no drums, no dialogue. "
    "STEP 5: DaVinci grade, teal shadows, amber highlights, lantern the only warm light. "
    "GATE: freeze one frame per scene beside the S1 still; Milo's ear, scarf, "
    "eye colour must match or re-render."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
