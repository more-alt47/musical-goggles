"""Audit an exported music catalog without scanning or modifying media files."""

import argparse
from collections import Counter
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON track export")
    parser.add_argument("--artist", help="Limit the report to an exact artist name, ignoring case")
    args = parser.parse_args()
    try:
        records = json.loads(args.input.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        parser.error(f"cannot read track export: {exc}")
    if not isinstance(records, list):
        parser.error("track export must be a JSON array")

    identities: Counter[tuple[str, str, str]] = Counter()
    artists: set[str] = set()
    duration = 0
    for index, record in enumerate(records, 1):
        if not isinstance(record, dict):
            parser.error(f"track {index}: expected an object")
        fields = [record.get(name) for name in ("artist", "album", "title")]
        if not all(isinstance(value, str) and value.strip() for value in fields):
            parser.error(f"track {index}: artist, album, and title must be nonblank strings")
        seconds = record.get("seconds")
        if type(seconds) is not int or seconds <= 0:
            parser.error(f"track {index}: seconds must be a positive integer")
        artist, album, title = (value.strip().casefold() for value in fields)
        if args.artist is not None and artist != args.artist.strip().casefold():
            continue
        identities[artist, album, title] += 1
        artists.add(artist)
        duration += seconds

    print(json.dumps({
        "tracks": identities.total(),
        "artists": len(artists),
        "duration_seconds": duration,
        "possible_duplicates": [
            {"artist": artist, "album": album, "title": title, "copies": copies}
            for (artist, album, title), copies in sorted(identities.items()) if copies > 1
        ],
    }, indent=2))


if __name__ == "__main__":
    main()
