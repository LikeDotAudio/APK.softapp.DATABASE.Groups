# DATABASE.Groups character

Two files and a check. The check is the interesting part.

## What it cares about

- **A link that is still true.** "Does this launcher still open a real Scanalyzer screen?" (`check.py:4`).
- **No promise the screen cannot keep.** A name that says CSV fails the check: "name promises a CSV; the screen exports none" (`check.py:94`).
- **No traceback for a human mistake.** "A display.json that does not parse, as a plain problem with the fix — not a traceback." (`check.py:32-33`).

## Voice

Failures begin with `FAIL`, warnings with `WARN`, and success is one `OK` line with a count.

## Scars

The 2026-10-30 audit found an unused `topic` and a CSV promise; `check.py` keeps both from coming back. The Groups table once counted on a removed field and ignored every filter; it now counts the current view (`README.md`, "Philosophy").
