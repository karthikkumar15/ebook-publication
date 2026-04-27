from pathlib import Path
import json

from common import ensure_dir, write_json


def load_manifest(manifest_path: Path) -> list[dict]:
    payload = json.loads(manifest_path.read_text())
    return payload.get("caseStudies", [])


def generate_assets(entries: list[dict], output_root: Path) -> None:
    for entry in entries:
        slug = entry["slug"]
        target = output_root / slug
        ensure_dir(target)
        write_json(
            target / "meta.json",
            {
                "kind": "case-study",
                "slug": slug,
                "title": entry["title"],
                "thumbnail": entry["thumbnail"],
                "ogImage": entry["ogImage"],
            },
        )


def main() -> None:
    manifest_path = Path("examples/sample-config/content.manifest.json")
    output_root = Path("output/examples/case-studies")
    ensure_dir(output_root)
    generate_assets(load_manifest(manifest_path), output_root)


if __name__ == "__main__":
    main()
