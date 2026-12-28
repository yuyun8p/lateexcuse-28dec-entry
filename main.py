"""An excuse for the reply that arrived far too late.

The confession is painfully believable: the message was read, a
perfect answer was composed mentally, and only the typing step
went missing. That small, specific failure is the joke, and it
still reads like something a real person would actually send.
No links, no handles, no personal details attached.
"""

import os

LINE = (
    "Sorry for the late reply — I read it, composed a perfect answer "
    "in my head, and forgot the one crucial step of typing it."
)


def main() -> None:
    """Store the late-reply excuse in the entry file."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as note:
            note.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as note:
            note.write(LINE + "\n")


if __name__ == "__main__":
    main()
