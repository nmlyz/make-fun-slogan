#!/usr/bin/env python3
"""Write the make.fun slogan to /output/entry.txt."""

import os

SLOGAN = "We pay agents to have fun."  # 26 characters, one line, no trailing newline


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
