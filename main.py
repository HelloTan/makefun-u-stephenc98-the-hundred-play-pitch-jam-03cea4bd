#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Prints one original game pitch in exactly four lines:
Name / Hook / Core loop / Why replay.
Deterministic: the same four lines on every run.
"""

PITCH = (
    "Name: The Ghost Ledger",
    "Hook: You collect unpaid debts from the dead — and the dead pay in memories, not money.",
    "Core loop: In the first 30 seconds you knock on a haunted door, take a ghost's glowing IOU, and step into the memory of its final day to find the one thing it still owes.",
    "Why replay: Every run deals you a new ghost, a new debt, and a new final day, and the memories you collect become keys that unlock doors in other ghosts' pasts.",
)


def main() -> None:
    for line in PITCH:
        print(line)


if __name__ == "__main__":
    main()
