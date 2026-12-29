# Instructions for AI coding agents

This repo finds RAW photos without an exported JPG and moves them to a separate folder. You are working on real photos, often a client's.

## Requirements

- Windows 10 or 11, Python 3.11 or newer (`py raw_cleanup.py ...`, no packages), or `raw_cleanup.exe` from the release ZIP with the same commands
- ExifTool: `winget install OliverBetz.ExifTool`

Do not run `raw_cleanup.py` without arguments: it asks questions in the window.

## Workflow

1. Ask for the RAW folder and for every folder with exported JPG files (album, prints, social media).
2. `py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export"` is a simulation. Show how many are exported, not exported and unsure.
3. If almost everything looks not exported, stop: an export folder is probably missing.
4. After the user confirms, add `--run`. To go back: `--undo` with the RAW folder.

## Rules

- Never delete RAW files or the `_not_exported` folder. The user does that.
- Never use `--run` before the user confirms the simulation.
- Use `--allow-undated` only if the user confirms that the undated JPG files are not from this shoot.
- Do not post client photos or `_raw_cleanup.csv`.

## Editing this repo

- `raw_cleanup.py` is the whole tool, standard library only. Tests: `py -m pip install pillow`, then `py tests/test_raw_cleanup.py`.
- `images/demo.gif` is a 10 to 15 second recording of real output. Record it again when the output changes.
- “More free tools” lists the author’s other public tools. When a new one is published, add it here, in all 9 languages.
