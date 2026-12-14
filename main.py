"""The funniest excuse you overslept with (<=120 chars)."""
import os

LINE = "My alarm rang, I negotiated a snooze treaty, and my blanket ratified it unanimously."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
