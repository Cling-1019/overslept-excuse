"""An oversleeping excuse, short enough to say while still half asleep."""

import os

LINE = (
    "I didn't oversleep; my snooze button and I signed a treaty, "
    "and it kept renegotiating the terms at dawn."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
