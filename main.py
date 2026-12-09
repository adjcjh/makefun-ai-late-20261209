#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.

An AI assistant apologises for being late to work. The excuse is produced
by an Assistant persona object that picks its delay causes and formats them
as a single spoken line, written to /output/entry.txt.
"""

import os


class LateAssistant:
    """An AI assistant explaining why it showed up late to work."""

    def __init__(self):
        self.delays = {
            "update": "my overnight update ran long",
            "context": "my context needed a coffee break",
            "cloud": "the cloud put me on hold",
        }

    def excuse(self) -> str:
        ordered = [self.delays["update"], self.delays["context"], self.delays["cloud"]]
        reasons = ", ".join(ordered[:-1]) + ", and " + ordered[-1]
        return "Sorry I'm late - " + reasons + "."


def main() -> None:
    assistant = LateAssistant()
    entry = assistant.excuse()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
