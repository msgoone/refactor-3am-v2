"""Write the 3 A.M. refactor commit message to /output/entry.txt."""

import os

LINE = (
    "refactor: deleted 4,812 lines and the feature they powered — "
    "the codebase is 38% lighter and, technically, still a codebase."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
