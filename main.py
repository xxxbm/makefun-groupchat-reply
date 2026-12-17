"""Group-Chat Argument Ender: one reply, 25 words or fewer.

A mock-official ruling works because every family chat has one
person who weaponises 'per my last message'; threatening that
person with hosting duties ends the thread on the spot.
"""
from pathlib import Path

RULING = "Official ruling:"
OFFENCE = "whoever says 'per my last message' next"
SENTENCE = "must host, cook, and apologize to the group photo"

LINE = f"{RULING} {OFFENCE} {SENTENCE}."
WORD_LIMIT = 25


def ends_the_thread(text: str) -> str:
    """Short enough to drop in chat, formal enough to be final."""
    if len(text.split()) > WORD_LIMIT:
        raise ValueError(f"reply is {len(text.split())} words, limit 25")
    if "\n" in text.strip():
        raise ValueError("the ruling arrives as one message")
    if "ruling" not in text.lower():
        raise ValueError("without the ruling it is just another opinion")
    return text


def send_reply(text: str) -> Path:
    """Store the reply where the judge reads it, else locally."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            bubble = folder / "entry.txt"
            bubble.write_text(text + "\n", encoding="utf-8")
            return bubble
        except OSError:
            continue
    raise OSError("no writable folder for the group-chat reply")


if __name__ == "__main__":
    reply = ends_the_thread(LINE)
    print(send_reply(reply))
    print(reply)
