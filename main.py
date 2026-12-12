import os
from pathlib import Path


def build_entry():
    opening = "I dropped your call on purpose"
    dash = "—"
    boss = 'your boss was about to say "circle back"'
    count = "for the ninth time today,"
    mercy = "and someone in this house had to show mercy."
    return f"{opening} {dash} {boss} {count} {mercy}"


def output_path():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw:
        if raw.endswith(".txt"):
            return Path(raw)
        return Path(raw) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    entry = build_entry()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry + "\n", encoding="utf-8")
    print(len(entry))


if __name__ == "__main__":
    main()
