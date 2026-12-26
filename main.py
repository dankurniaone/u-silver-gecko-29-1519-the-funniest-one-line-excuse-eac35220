import os
from pathlib import Path

LINE = (
    "Sorry, Pak Dimas, you read Monday's agenda like a bedtime story, "
    "so my notebook kept my cheek print like a pillow."
)


def destinations():
    places = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        places.append(Path(configured))
    for fallback in (Path("/output"), Path("./output")):
        if fallback not in places:
            places.append(fallback)
    return places


def main():
    for place in destinations():
        try:
            place.mkdir(parents=True, exist_ok=True)
            (place / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
