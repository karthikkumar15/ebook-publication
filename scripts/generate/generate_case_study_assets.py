from pathlib import Path

from common import write_json


def main() -> None:
    output_root = Path("output/examples/case-studies")
    output_root.mkdir(parents=True, exist_ok=True)
    write_json(output_root / "meta.json", {"kind": "case-study"})


if __name__ == "__main__":
    main()
