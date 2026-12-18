import os
from pathlib import Path

TEXT = (
    "Day 3 of the 5-minute favicon swap: I have renamed 412 files, "
    "deleted the homepage twice, and the favicon is now legally my supervisor."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        path = Path(configured)
        path.mkdir(parents=True, exist_ok=True)
        return path
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local


def main() -> None:
    (output_dir() / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
