# Track export format

Export a UTF-8 JSON array with one object per catalog entry:

| Field | Meaning |
| --- | --- |
| `artist` | Display artist, not blank |
| `album` | Release title, not blank |
| `title` | Track title, not blank |
| `seconds` | Positive whole-second duration |

Extra fields are ignored. Empty arrays produce an empty report. If the same
release exists in several editions, check the original export before removing
anything: this tool doesn't compare audio, edition IDs, or track numbers.
