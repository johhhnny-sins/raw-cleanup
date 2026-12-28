"""RAW Cleanup: finds the RAW photos that were never exported to JPG and moves them out of the way.

  raw_cleanup.py RAW_FOLDER --jpg JPG_FOLDER          simulation: counts, moves nothing
  raw_cleanup.py RAW_FOLDER --jpg JPG_FOLDER --run    moves them to "RAW_FOLDER_not_exported"
  raw_cleanup.py RAW_FOLDER --undo                    moves them back

Photos are matched by camera model and capture time from EXIF, so renamed JPG files still match.
Nothing is ever deleted. When in doubt, the RAW stays where it is.
"""
import argparse
import csv
import io
import os
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

RAW = {".nef", ".nrw", ".cr2", ".cr3", ".crw", ".arw", ".dng", ".rw2", ".raf", ".orf", ".pef", ".srw"}
JPG = {".jpg", ".jpeg"}
REPORT = "_raw_cleanup.csv"
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def find_exiftool():
    exe = os.environ.get("EXIFTOOL") or shutil.which("exiftool")
    if not exe:
        for base in (r"%LOCALAPPDATA%\Programs\ExifTool", r"%ProgramFiles%\ExifTool"):
            p = Path(os.path.expandvars(base), "ExifTool.exe")
            if p.exists():
                exe = str(p)
    return exe or sys.exit("ExifTool not found. Install it with:  winget install OliverBetz.ExifTool")


def walk(folder, exts, skip):
    skip = os.path.normcase(skip)
    for d, dirs, names in os.walk(folder):
        dirs[:] = [x for x in dirs if os.path.normcase(os.path.join(d, x)) != skip and not os.path.islink(os.path.join(d, x))]
        for n in names:
            if os.path.splitext(n)[1].lower() in exts:
                yield os.path.join(d, n)


def norm(p):
    return os.path.normcase(os.path.abspath(p))


def read_exif(paths):
    """{path: (model, date, subsecond)}. Files ExifTool cannot read are missing from the result."""
    out = {}
    with tempfile.TemporaryDirectory() as t:
        args = Path(t, "files.txt")
        for i in range(0, len(paths), 2000):
            args.write_text("\n".join(paths[i:i + 2000]) + "\n", encoding="utf-8")
            r = subprocess.run([find_exiftool(), "-fast2", "-csv", "-charset", "filename=utf8", "-Model", "-DateTimeOriginal",
                                "-SubSecTimeOriginal", "-@", str(args)], capture_output=True, creationflags=NO_WINDOW)
            for row in csv.DictReader(io.StringIO(r.stdout.decode("utf-8", "replace"))):
                date = (row.get("DateTimeOriginal") or "").strip()
                if date.startswith("0000") or not date[:4].isdigit():
                    date = ""
                out[norm(row["SourceFile"])] = ((row.get("Model") or "").strip(), date, (row.get("SubSecTimeOriginal") or "").strip())
            print(f"  read {min(i + 2000, len(paths))}/{len(paths)}", flush=True)
    return out


def classify(raws, jpgs, exif):
    """{raw: status}. Only 'not exported' is ever moved."""
    second, exact, vague = set(), set(), set()
    for j in jpgs:
        model, date, sub = exif.get(norm(j), ("", "", ""))
        if date:
            second.add(date)
            exact.add((model, date, sub))
            if not (model and sub):
                vague.add(date)   # the export dropped the model or the fraction: the whole second is in doubt
    stems = {Path(j).stem.lower() for j in jpgs}
    out = {}
    for r in raws:
        model, date, sub = exif.get(norm(r), ("", "", ""))
        if (model, date, sub) in exact and date and model and sub:
            out[r] = "exported"
        elif Path(r).stem.lower() in stems:
            out[r] = "exported (same name)"
        elif not date:
            out[r] = "unsure: no date in the RAW"
        elif date in second and (date in vague or not (model and sub)):
            out[r] = "unsure: a JPG from the same second"
        else:
            out[r] = "not exported"
    return out


def sidecars(raw):
    p = Path(raw)
    return [x for x in (p.with_suffix(".xmp"), Path(raw + ".xmp")) if x.exists()]


def move(src, dst):
    if os.path.lexists(dst):
        raise OSError(f"already there: {dst}")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.splitdrive(src)[0].lower() != os.path.splitdrive(dst)[0].lower():
        raise OSError("the destination must be on the same drive")
    os.rename(src, dst)


def gb(n):
    return f"{n / 1e9:.2f} GB" if n >= 1e8 else f"{n / 1e6:.1f} MB"


def undo(root, out):
    if not os.path.isdir(out):
        sys.exit(f"Nothing to move back: {out} does not exist.")
    back, left = 0, []
    for d, _, names in os.walk(out):
        for n in names:
            src = os.path.join(d, n)
            rel = os.path.relpath(src, out)
            if rel == REPORT:
                continue
            try:
                move(src, os.path.join(root, rel))
                back += 1
            except OSError as e:
                left.append(f"{rel}: {e}")
    print(f"Moved back: {back} files.")
    for x in left:
        print("  not moved: " + x)
    if not left:
        report = os.path.join(out, REPORT)
        if os.path.exists(report):
            os.remove(report)
        for d, _, _ in os.walk(out, topdown=False):
            try:
                os.rmdir(d)
            except OSError:
                pass
    return 1 if left else 0


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?", help="the folder with RAW photos")
    ap.add_argument("--jpg", action="append", default=[], metavar="FOLDER", help="where the exported JPG files are; can be used more than once")
    ap.add_argument("--run", action="store_true", help="move the RAW files that were not exported")
    ap.add_argument("--undo", action="store_true", help="move them back")
    ap.add_argument("--allow-undated", action="store_true", help="continue even if some JPG files have no date and match no RAW")
    a = ap.parse_args(argv)
    ask = not a.folder
    if ask:
        print(__doc__)
        a.folder = input("Drag the RAW folder here and press Enter: ").strip().strip('"')
        a.jpg = [x for x in [input("Drag the folder with the exported JPG files here and press Enter: ").strip().strip('"')] if x]
    root = os.path.abspath(a.folder)
    if not os.path.isdir(root) or os.path.dirname(root) == root:
        sys.exit("Give a folder with RAW photos, not a whole drive.")
    out = f"{root}_not_exported"
    if a.undo:
        return undo(root, out)
    for j in a.jpg:
        if not os.path.isdir(j):
            sys.exit(f"JPG folder not found: {j}")
    raws = sorted(set(walk(root, RAW, out)))
    jpgs = sorted({os.path.abspath(p) for f in [root, *a.jpg] for p in walk(f, JPG, out)})
    print(f"RAW files: {len(raws)}. JPG files: {len(jpgs)}.")
    if not raws:
        return 0
    if not jpgs:
        sys.exit("No JPG files found, so every RAW would look unused. Stopped. Give the export folder with --jpg.")
    exif = read_exif(raws + jpgs)
    status = classify(raws, jpgs, exif)
    raw_stems = {Path(r).stem.lower() for r in raws}
    undated = [j for j in jpgs if not exif.get(norm(j), ("", "", ""))[1] and Path(j).stem.lower() not in raw_stems]
    size = Counter()
    for r, s in status.items():
        size[s] += os.path.getsize(r)
    for s, n in Counter(status.values()).most_common():
        print(f"  {n:>7}  {gb(size[s]):>10}  {s}")
    orphans = [r for r, s in status.items() if s == "not exported"]
    if undated:
        print(f"WARNING: {len(undated)} JPG files have no capture date and match no RAW by name, for example {os.path.basename(undated[0])}.")
        print("Their RAW files cannot be recognised and would look unused.")
        if not a.allow_undated:
            print("Stopped. Export them with metadata, or add --allow-undated if they are not from this shoot.")
            return 1
    if len(orphans) == len(raws):
        sys.exit("No RAW matches any JPG. This is probably the wrong JPG folder. Stopped.")
    if not orphans:
        return 0
    if ask and input(f"Type YES to move {len(orphans)} RAW files to {out}, or press Enter to stop: ").strip() == "YES":
        a.run = True
    if not a.run:
        for r in orphans[:10]:
            print("  would move: " + os.path.relpath(r, root))
        print("Simulation: nothing was moved. Add --run to move them.")
        return 0
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, REPORT), "a", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows([os.path.relpath(r, root), s] for r, s in status.items())
    keep = {os.path.splitext(norm(r))[0] for r, s in status.items() if s != "not exported"}
    moved, errors = 0, []
    for r in orphans:
        try:
            side = [x for x in sidecars(r) if os.path.splitext(norm(r))[0] not in keep]
            move(r, os.path.join(out, os.path.relpath(r, root)))
            moved += 1
            for x in side:
                if x.exists():
                    move(str(x), os.path.join(out, os.path.relpath(x, root)))
        except OSError as e:
            errors.append(f"{r}: {e}")
    print(f"Moved: {moved} RAW files to {out}")
    for e in errors:
        print("  not moved: " + e)
    print("Check that folder before you delete it. --undo moves everything back.")
    return 1 if errors else 0


if __name__ == "__main__":
    code = main()
    if len(sys.argv) == 1:
        input("Press Enter to close.")
    sys.exit(code)
