"""A dying laptop's last line, written to /output/entry.txt."""

import os

# Revised for punch: shorter, two dying wishes, tabs get the last laugh.
LINE = (
    "Tell my charger I loved her. Tell Chrome the 47 tabs "
    "can stop pretending they'll be read."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
