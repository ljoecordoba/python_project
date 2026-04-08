"""Demonstrate simple file I/O using a temporary file path."""

from pathlib import Path


def demo(tmp_dir: Path = None):
    # If tmp_dir not provided, use current directory (non-destructive small demo)
    base = tmp_dir or Path('.')
    p = base / "demo_text.txt"
    p.write_text("line1\nline2\n")
    content = p.read_text()
    # clean up if we created the file in the tmp dir
    if tmp_dir:
        p.unlink()
    return {"path": str(p), "content": content}
