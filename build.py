"""Build the production site from the checked-in V6.3 release."""
from pathlib import Path
import hashlib
import io
import zipfile

root = Path(__file__).resolve().parent
pieces = sorted((root / "release-v63").glob("part-*"))
data = b"".join(piece.read_bytes() for piece in pieces)
if hashlib.sha256(data).hexdigest() != "50a91ef8ea988283b460f6ee2e3a4854841272631f0ae28b0764d50db766b527":
    raise RuntimeError("Incomplete V6.3 archive")
output = root / "dist"
with zipfile.ZipFile(io.BytesIO(data)) as archive:
    if archive.testzip() or len(archive.namelist()) != 206:
        raise RuntimeError("Damaged release")
    archive.extractall(output)
if "V6.3" not in (output / "index.html").read_text(encoding="utf-8"):
    raise RuntimeError("Wrong version")
print("V6.3 ready: 33 previews and local editor assets")
