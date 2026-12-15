"""Late excuse entry, drainage edition."""

import pathlib

LATE_LINE = "I accidentally made eye contact with a neighbor who loves talking about municipal drainage."


def emit_late():
    folder = pathlib.Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LATE_LINE, encoding="utf-8")
    print(LATE_LINE)


if __name__ == "__main__":
    emit_late()
