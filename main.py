from pathlib import Path

ENTRY = (
    "Scatter grated Parmesan in a hot nonstick pan and crack one egg on top. "
    "When the white sets, snap off a golden, lacy edge and dunk it in the runny yolk."
)


def write_entry(directory):
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    try:
        write_entry(Path("/output"))
    except OSError:
        write_entry(Path(__file__).resolve().parent / "output")
