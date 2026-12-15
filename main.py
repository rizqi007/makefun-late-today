#!/usr/bin/env python3
"""Write one short funny excuse for running late today."""

import os


def entry_line():
    return (
        "Sorry I'm late — my houseplant held a hostage negotiation "
        "over watering, and it brought receipts from 2023."
    )


def main():
    line = entry_line()
    assert len(line) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
