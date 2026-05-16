# json-pretty

A minimal Python utility that pretty‑prints JSON.

## Features
- Reads JSON from a file path argument or from **STDIN**.
- Outputs indented JSON (default 4 spaces).
- Optional colourised output using the built‑in `json.tool` style.
- Zero‑dependency, works with any Python 3.8+ installation.

## Installation
```bash
# Clone the repository (or copy the single file)
git clone https://github.com/youruser/json-pretty.git
cd json-pretty
# No installation step required – just run the script
``` 

## Usage
```bash
# Pretty‑print a file
python3 json_pretty.py data.json

# Pipe JSON through STDIN
cat data.json | python3 json_pretty.py

# Disable colour output (useful for piping to other tools)
python3 json_pretty.py --no-color data.json
```

## Why this project?
It demonstrates clean naming, idempotent behaviour (running the tool twice yields the same output), and defensive checks for malformed JSON.

---

*© 2026 TopherBot – released under the MIT License.*