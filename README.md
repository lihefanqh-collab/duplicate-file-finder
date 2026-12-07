# Duplicate File Finder

Find files with matching sizes and SHA-256 hashes. Report possible storage savings without deleting anything.

## Quick start

Requires Python 3.9+; no third-party dependencies. Clone or download this repository, then run:

```sh
python duplicate_finder.py .
python duplicate_finder.py . --min-size 1048576 --json
```

## Tests

```sh
python -m unittest discover -v
```

## Notes

Skips symlinks and repeated hard-link inodes. Savings are logical byte counts, not physical filesystem allocation. Recheck files before manually deleting anything. Exit status 2 indicates scan errors or invalid input.
