"""Install a checksum-pinned official iyi release into a runner-local directory."""
from pathlib import Path
import hashlib
import os
import platform
import shutil
import tarfile
import urllib.request
import zipfile

VERSION = "0.22.0"
ASSETS = {
    "linux-x86_64": ("tar.gz", "a6e5710e276b2b63b93591e1a6c6012d6df2a091898fc34ff3fdb99bb13d2038"),
    "darwin-arm64": ("tar.gz", "e5bf385f86ad4eddf4515f3f55c3715ba71b47c08b7428f1c236dcb991e383de"),
    "windows-x86_64": ("zip", "b784489390127f5d26a95016c7593256f3ebad2df0529d0c2058cdbafda8325b"),
}


def main():
    machine = platform.machine().lower()
    arch = {"amd64": "x86_64", "aarch64": "arm64"}.get(machine, machine)
    target = f"{platform.system().lower()}-{arch}"
    ext, checksum = ASSETS[target]
    filename = f"iyi-{VERSION}-{target}.{ext}"
    root = Path(os.environ.get("RUNNER_TEMP", ".")) / "iyi-toolchain"
    root.mkdir(parents=True, exist_ok=True)
    archive = root / filename
    url = f"https://github.com/iyilang/iyi/releases/download/v{VERSION}/{filename}"
    with urllib.request.urlopen(url, timeout=180) as response, archive.open("wb") as output:
        shutil.copyfileobj(response, output)
    with archive.open("rb") as source:
        actual = hashlib.file_digest(source, "sha256").hexdigest()
    if actual != checksum:
        raise RuntimeError("iyi archive checksum mismatch")
    if ext == "zip":
        with zipfile.ZipFile(archive) as bundle:
            bundle.extractall(root)
    else:
        with tarfile.open(archive) as bundle:
            bundle.extractall(root, filter="data")
    executable = "iyi.exe" if target.startswith("windows") else "iyi"
    bin_dir = next(p.parent for p in root.rglob(executable) if p.is_file() and p.parent.name == "bin")
    print(f"Installed iyi {VERSION} at {bin_dir}")
    if path_file := os.environ.get("GITHUB_PATH"):
        with open(path_file, "a", encoding="utf-8") as output:
            output.write(f"{bin_dir.resolve()}\n")


if __name__ == "__main__":
    main()
