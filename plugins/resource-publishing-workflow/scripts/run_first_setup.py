from pathlib import Path


def setup_required() -> bool:
    return not Path("config/project.config.json").exists()


if __name__ == "__main__":
    print("SETUP_REQUIRED" if setup_required() else "SETUP_COMPLETE")
