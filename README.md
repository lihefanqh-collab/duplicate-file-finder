# Duplicate File Finder

[![CI](https://github.com/lihefanqh-collab/duplicate-file-finder/actions/workflows/ci.yml/badge.svg)](https://github.com/lihefanqh-collab/duplicate-file-finder/actions/workflows/ci.yml)

[简体中文](README.zh-CN.md) · [MIT License](LICENSE) · [Changelog](CHANGELOG.md)

Find duplicate files by size and SHA-256 without deleting anything.

![Illustrative terminal output](docs/demo.svg)

## Install

Python 3.9+; no third-party runtime dependencies.

```sh
git clone https://github.com/lihefanqh-collab/duplicate-file-finder.git
cd duplicate-file-finder
python -m pip install .
```

Alternatively, run `python -m pip install "git+https://github.com/lihefanqh-collab/duplicate-file-finder.git"` in a virtual environment. Not currently published to PyPI.

## Usage

```sh
duplicate-file-finder .
duplicate-file-finder . --min-size 1048576 --json
```

Without installing, run `python duplicate_finder.py --help`.

### Exclude noisy directories

```sh
duplicate-file-finder . --exclude-dir .git --exclude-dir node_modules --exclude-dir __pycache__
```

Repeat `--exclude-dir` to skip exact directory names at any nesting level. Symbolic-link scan roots are rejected. Use `--version` to inspect the installed version.

## Testing

```sh
python -m unittest discover -v
```

Skips symlinks and repeated hard-link inodes. Savings are logical bytes, not physical disk usage. Exit code 2 indicates scan errors or invalid input. Recheck files before deleting anything.

## Contributing

Bug reports and focused pull requests are welcome. If this tool saves you time, consider starring the repository.

## License

[MIT](LICENSE).
