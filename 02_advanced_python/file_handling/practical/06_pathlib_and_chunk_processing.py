"""Path operations and streaming binary files.

Path joins paths with /; relative paths depend on the working directory.
Read text with an explicit encoding. Binary mode returns bytes.
For large files, process bounded chunks rather than read() all at once.
The example writes only inside a temporary directory.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256

def copy_and_digest(source, destination, chunk_size=4096):
    if chunk_size <= 0:
        raise ValueError("positive chunk size required")
    digest = sha256()
    with source.open("rb") as src, destination.open("xb") as dst:
        while chunk := src.read(chunk_size):
            dst.write(chunk)
            digest.update(chunk)
    return digest.hexdigest()

with TemporaryDirectory() as folder:
    root = Path(folder)
    source = root / "source.bin"
    target = root / "copy.bin"
    payload = b"hello" * 3000
    source.write_bytes(payload)
    assert copy_and_digest(source, target, 7) == sha256(payload).hexdigest()
    assert target.read_bytes() == payload
    text = root / "notes.txt"
    text.write_text("Python\nनमस्ते\n", encoding="utf-8")
    with text.open(encoding="utf-8") as handle:
        assert [line.rstrip("\n") for line in handle] == ["Python", "नमस्ते"]
    assert sorted(p.name for p in root.glob("*.bin")) == ["copy.bin", "source.bin"]
# Exclusive creation prevents accidental overwrites; a failed copy
# may leave a partial destination. Use a temporary file and replace
# when an atomic publish step is needed.
print("Pathlib and chunks: checks passed")
