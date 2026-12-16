"""Create a portable starter in a new workspace without touching existing files."""
import argparse
import shutil
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "assets" / "starter"
    if args.destination.exists():
        parser.error("Choose a new folder. This destination already exists.")
    shutil.copytree(source, args.destination, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    print(args.destination.resolve())

if __name__ == "__main__":
    main()
