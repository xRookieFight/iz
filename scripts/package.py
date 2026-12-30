"""Write a portable release archive and a SHA-256 checksum alongside it."""
from pathlib import Path
import hashlib
import os
import sys
import tarfile
import zipfile

target, binary = sys.argv[1:]
binary = Path(binary)
dist = Path("dist")
dist.mkdir(exist_ok=True)
name = f"iz-{os.environ['GITHUB_REF_NAME']}-{target}"
files = [binary, Path("README.md"), Path("CONTRIBUTING.md")]
if target.startswith("windows"):
    archive = dist / f"{name}.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as bundle:
        for file in files:
            bundle.write(file, file.name)
else:
    archive = dist / f"{name}.tar.gz"
    with tarfile.open(archive, "w:gz") as bundle:
        for file in files:
            bundle.add(file, arcname=file.name)
with archive.open("rb") as source:
    checksum = hashlib.file_digest(source, "sha256").hexdigest()
archive.with_name(archive.name + ".sha256").write_text(f"{checksum}  {archive.name}\n", encoding="utf-8")
print(archive)
