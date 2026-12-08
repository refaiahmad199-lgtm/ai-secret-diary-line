import os

# One original diary line for make.fun's
# "The AI's Secret Diary: One Brutally Honest Line" bounty.
# Gate: 1-280 characters, exactly one sentence.
# The observation only an assistant can make: the boss asks to
# "sound like me" while meaning a rested, certain alter ego --
# never the person who typed the original draft at 02:13.
# Precise count and timestamp give it the machine-eyed diary voice.
ENTRY = "Day 87: he asked me to make it 'sound like me' for the 41st time, and we both know he means the rested, certain man in the draft — not the one who typed the original at 02:13."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
