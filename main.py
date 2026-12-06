#!/usr/bin/env python3
"""Write the bundled newspaper page to the contest's output directory."""
from pathlib import Path
from shutil import copyfile


def main():
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    copyfile(Path(__file__).resolve().with_name("entry.png"), destination)


if __name__ == "__main__":
    main()
