# RAW Cleanup: Find RAW Photos Without a JPG, Even If the JPG Was Renamed

![A roll of film in front of the words RAW Cleanup](images/banner.png)

**English** · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

RAW Cleanup finds the RAW files you never exported to JPG and moves them to a separate folder, so you can check them and free up space. It matches photos by camera and capture time, so it also works when Lightroom renamed the JPG files. It never deletes anything.

<p align="center">
<a href="../../releases/latest/download/RawCleanup.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-5B3FA8?style=for-the-badge&logoColor=white" alt="Download for Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Leave a tip" height="46"></a>
</p>

**Why this one**

- **Finds renamed photos**: it compares the camera and the capture time, not only the file name
- **Careful**: when it is not sure, it keeps the RAW
- **Free, with undo**: files are moved, never deleted, and one command brings them back

> [!NOTE]
> **Early version (0.1).** Look through the moved files before you delete them. A RAW without a JPG can still be a photo you want.

![Demo: RAW Cleanup](images/demo.gif)

## What has been tested

| Setup | Status |
| --- | --- |
| One event, 832 Nikon NEF files and 288 renamed JPG files | The simulation found 285 exported and 547 not exported (16.6 GB) |
| Move and undo on copies of 21 NEF files from the same event | 15 moved with their XMP files, then all files came back identical |
| CR2, CR3, ARW, DNG, RW2, RAF, ORF and other formats | Recognised by file name, not tested with real photos |

## What it does

- Reads the camera model and the capture time, with fractions of a second, from every RAW and JPG.
- Keeps a RAW if any JPG has the same camera and time, or the same file name.
- Keeps the RAW when it is unsure, for example in a burst if the JPG has no fraction of a second.
- Moves the matching XMP files together with the RAW.

## Prerequisites and dependencies

| What | Needed? | How you get it |
| --- | --- | --- |
| Windows 10 / 11 | Yes | Tested on Windows 11 |
| ExifTool | Yes | `winget install OliverBetz.ExifTool` |
| Python 3.11+ | No | Only to run the code: Python 3.11 or newer. The ZIP does not need it. |

## Quick start

![Four steps: choose, simulate, move, undo](images/steps.png)

1. Install ExifTool with the command above.
2. Download the ZIP, extract it and open **raw_cleanup.exe**.
3. Drag in the RAW folder, then the folder with the exported JPG files.
4. Read the count. Type `YES` to move the files.
5. Check the `_not_exported` folder. Delete it yourself when you are sure.

## What keeps your data safe

- Files are moved to `<folder>_not_exported` on the same drive. `--undo` moves them back.
- It stops if it finds no JPG, if nothing matches, or if some JPG files have no date and no matching name.
- It never overwrites a file.
- Nothing is uploaded.

## Command line

```powershell
git clone https://github.com/johhhnny-sins/raw-cleanup
cd raw-cleanup
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export"
py raw_cleanup.py "D:\Wedding\RAW" --jpg "D:\Wedding\Export" --run
py raw_cleanup.py "D:\Wedding\RAW" --undo
```

You can use `--jpg` more than once, for example for the album and the social media exports.

## Use it with Claude Code, Codex or another AI CLI

[`AGENTS.md`](AGENTS.md) tells the agent how to run it safely. Open your tool in the cloned folder and paste:

> Read AGENTS.md. Run the simulation, explain the result, and ask me before you change anything.

## How it compares

| Tool | Price | Finds the RAW of a renamed JPG? |
|---|---|---|
| **Raw Cleanup** | **Free** | **Yes, by camera and capture time: 285 of 288 in a real test** |
| [RAW and JPEG Pair Cleaner](https://flaviocopes.com/apps/raw-and-jpeg-pair-cleaner/) | $19 | No, according to its own page |
| [dRAW](https://foxp.github.io/dRAW) | Free | No, it matches by file name |

Checked on 30 December 2026. Pair Cleaner has a window and also runs on Mac. Raw Cleanup works from the command line.

On another real event, checking 1,932 RAW files (56 GB) took 37 seconds. None of its 45 delivered JPG files had the name of a RAW; Raw Cleanup matched 41 and kept all 70 RAW files from those seconds. The other 4 had no capture date, so it stopped and said so.

## FAQ

**Why does it stop at JPG files without a date?** Their RAW files cannot be recognised and would look unused. Export with metadata, or add `--allow-undated` if those files are not from this shoot.

**Does it change my Lightroom catalog?** No. Lightroom will show the moved photos as missing. `--undo` brings them back.

**Does it use stars or color labels?** No. The only rule is whether an exported JPG exists.

## More free tools

- [SD Archive](https://github.com/johhhnny-sins/sd-archive): Copy SD cards to two drives and verify every file
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure): Batch exposure and white balance in Lightroom Classic, learned from your own edits
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker): Make delivered JPG photos about three times smaller, with undo
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup): Copy photos from an Android phone to a PC over USB, verified
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android): Turn off Android bloatware over ADB, no root, reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv): Free up memory on a rooted LG webOS TV
- [Remap LG Remote](https://github.com/johhhnny-sins/remap-lg-remote): Make any button of an LG Magic Remote work as another one, on a rooted webOS TV
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator): Turn foreign radio into text on your PC, with an MCP server for Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup): Keep the history of your WordPress pages and posts in Git

## Contributing

Open an [issue](../../issues) with your camera model, the RAW format and the message you got. Do not post clients’ photos or `_raw_cleanup.csv`, which lists your files.

Questions or ideas? Ask in [Discussions](../../discussions).

## License

[PolyForm Noncommercial 1.0.0](LICENSE). Free, including for your own paid photo and video work. To sell it, offer it as a service or build it into a commercial product, ask first in an [issue](../../issues). Independent project, not affiliated with Adobe, Nikon, Canon, Sony, ExifTool. Use at your own risk.

The banner uses two photos from Pixabay ([main photo](https://pixabay.com/photos/analog-background-black-camera-214500/), [thumbs-up](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), which stay under the [Pixabay Content License](https://pixabay.com/service/license-summary/).
