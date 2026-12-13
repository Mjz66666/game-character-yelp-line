"""Write the one-line make.fun bounty entry."""

import os

SENTENCE = "★★★☆☆ Would respawn for him again: he dies to the same trap, apologises to me out loud, then steps on it to check."


def validate(sentence):
    if not 1 <= len(sentence) <= 199:
        raise ValueError(f"Entry must contain 1–199 characters, got {len(sentence)}")


def write_entry(sentence, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(sentence + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    validate(SENTENCE)
    output_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(SENTENCE, output_dir)
