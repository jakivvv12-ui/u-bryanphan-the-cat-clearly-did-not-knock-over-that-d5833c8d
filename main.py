import os
import struct
from pathlib import Path


def main():
    source = Path(__file__).with_name("entry.png")
    data = source.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry must be PNG"
    assert len(data) <= 1024 * 1024, "entry exceeds 1 MiB"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (1024, 1024), "entry must be 1024x1024"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
