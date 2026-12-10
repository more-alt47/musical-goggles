# Musical Goggles

Audit a music-library export before merging catalogs. The report totals tracks
and listening time and flags repeated artist, album, and title combinations
for manual review.

## Quick start

Requires Python 3.11+. No third-party packages.

```sh
python3 app.py sample.json
python3 app.py sample.json --artist "North Pier"
python3 -m unittest discover -s tests
```

The sample includes a repeated track so you can see what a duplicate candidate
looks like. Matches ignore case and surrounding whitespace. A candidate is
not proof that the audio files are identical.

See [the export format](docs/export-format.md) before preparing your own data.
The tool reads only the JSON file you pass it: it does not open audio files,
contact streaming services, or load integration configuration.
