from pathlib import Path
import json

from common import ensure_dir, write_json


def load_manifest(manifest_path: Path) -> list[dict]:
    payload = json.loads(manifest_path.read_text())
    return payload.get("ebooks", [])


def generate_assets(entries: list[dict], output_root: Path) -> None:
    for entry in entries:
        slug = entry["slug"]
        target = output_root / slug
        ensure_dir(target)
        write_json(
            target / "meta.json",
            {
                "kind": "ebook",
                "slug": slug,
                "title": entry["title"],
                "publicPdfPath": entry["publicPdfPath"],
                "coverImage": entry["coverImage"],
                "ogImage": entry["ogImage"],
            },
        )


def main() -> None:
    manifest_path = Path("examples/sample-config/content.manifest.json")
    output_root = Path("output/examples/ebooks")
    ensure_dir(output_root)
    generate_assets(load_manifest(manifest_path), output_root)


if __name__ == "__main__":
    main()
