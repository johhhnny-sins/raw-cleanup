# Builds the ZIP for people without Python. Needs Python 3.11 or newer and ExifTool.
# Run: powershell -ExecutionPolicy Bypass -File build.ps1
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$py = '.venv\Scripts\python.exe'
if (-not (Test-Path $py)) { py -3 -m venv .venv }
& $py -m pip install -q --disable-pip-version-check pyinstaller==6.22.3 pillow
if ($LASTEXITCODE) { throw 'pip failed' }
& $py -B -W ignore tests\test_raw_cleanup.py
if ($LASTEXITCODE) { throw 'tests failed' }
& $py -m PyInstaller --noconfirm --clean --log-level WARN --onedir --console --name raw_cleanup --distpath build\dist --workpath build\work --specpath build --exclude-module PIL raw_cleanup.py
if ($LASTEXITCODE) { throw 'PyInstaller failed' }
Copy-Item LICENSE, README.md, README.ro.md build\dist\raw_cleanup
& $py -c "import shutil; shutil.make_archive('build/RawCleanup', 'zip', 'build/dist')"
Get-Item build\RawCleanup.zip | Select-Object Name, Length
