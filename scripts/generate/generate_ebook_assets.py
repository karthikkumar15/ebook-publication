from pathlib import Path

from common import write_json


def main() -> None:
    output_root = Path("output/examples/ebooks")
    output_root.mkdir(parents=True, exist_ok=True)
    write_json(output_root / "meta.json", {"kind": "ebook"})


if __name__ == "__main__":
    main()
