"""Real ExifTool, generated files (ExifTool goes by content, so the test RAW files are small JPEGs named .dng). Needs Pillow. py -B tests\\test_raw_cleanup.py"""
import io, os, sys, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import raw_cleanup as c
from PIL import Image


def make(path, date="2026:06:14 12:00:00", sub="10", model="CAM A"):
    ex = Image.Exif(); ex[0x0110] = model
    ifd = ex.get_ifd(0x8769)
    if date: ifd[0x9003] = date
    if sub: ifd[0x9291] = sub
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", (8, 8)).save(path, format="JPEG", exif=ex)


class T(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.raw, self.jpg = Path(self.t.name, "RAW ă"), Path(self.t.name, "Export")
        self.out = Path(f"{self.raw}_not_exported")
        make(self.raw / "DSC_1.dng"); make(self.raw / "DSC_2.dng", sub="20"); make(self.raw / "sub" / "DSC_3.dng", date="2026:06:14 13:00:00")
        make(self.jpg / "Ana & Mihai 001.jpg")
        for n in ("DSC_1", "DSC_2"):
            (self.raw / f"{n}.xmp").write_text(n)

    def tearDown(self):
        self.t.cleanup()

    def go(self, *a):
        out = io.StringIO(); out.reconfigure = lambda **k: None
        with redirect_stdout(out):
            code = c.main([str(self.raw), *a])
        return code, out.getvalue()

    def names(self, d):
        return sorted(p.name for p in d.rglob("*") if p.is_file())

    def test_simulate_run_undo(self):
        before = self.names(self.raw)
        self.assertEqual(self.go("--jpg", str(self.jpg))[0], 0)
        self.assertEqual(before, self.names(self.raw))
        code, out = self.go("--jpg", str(self.jpg), "--run")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.names(self.raw), ["DSC_1.dng", "DSC_1.xmp"])
        self.assertEqual(self.names(self.out), ["DSC_2.dng", "DSC_2.xmp", "DSC_3.dng", "_raw_cleanup.csv"])
        self.assertEqual(self.go("--undo")[0], 0)
        self.assertEqual(before, self.names(self.raw))
        self.assertFalse(self.out.exists())

    def test_doubt_keeps_the_raw(self):
        make(self.jpg / "no fraction.jpg", date="2026:06:14 13:00:00", sub="")
        make(self.raw / "nodate.dng", date="", sub="")
        make(self.raw / "DSC_9.dng", date="2026:06:14 15:00:00"); make(self.jpg / "dsc_9.jpg", date="", sub="")
        code, out = self.go("--jpg", str(self.jpg), "--run")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.names(self.out), ["DSC_2.dng", "DSC_2.xmp", "_raw_cleanup.csv"])

    def test_refuses(self):
        with self.assertRaises(SystemExit):
            self.go("--run")                                             # no JPG at all
        make(self.jpg / "stripped.jpg", date="", sub="")
        self.assertEqual(self.go("--jpg", str(self.jpg), "--run")[0], 1)  # a JPG we cannot match
        self.assertFalse(self.out.exists())
        (self.jpg / "stripped.jpg").unlink()
        make(self.jpg / "Ana & Mihai 001.jpg", date="2020:01:01 10:00:00")
        with self.assertRaises(SystemExit):
            self.go("--jpg", str(self.jpg), "--run")                     # wrong JPG folder
        self.assertFalse(self.out.exists())

    def test_undo_never_overwrites(self):
        self.go("--jpg", str(self.jpg), "--run")
        (self.raw / "DSC_2.dng").write_bytes(b"new")
        self.assertEqual(self.go("--undo")[0], 1)
        self.assertEqual((self.raw / "DSC_2.dng").read_bytes(), b"new")
        self.assertTrue((self.out / "DSC_2.dng").exists())


if __name__ == "__main__":
    unittest.main()
