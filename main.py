#!/usr/bin/env python3
"""Emit the dog's text message for the make.fun harness."""

from pathlib import Path

LINE = (
    "Day 1,204 of asking: why does the vacuum get to eat off the floor "
    "and I don't? Explain yourself. Bring cheese."
)
LIMIT = 160


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the text must not be blank")
    if len(cleaned) > LIMIT:
        raise ValueError(f"{len(cleaned)} characters exceeds the {LIMIT} limit")
    if "\n" in cleaned or "  " in cleaned:
        raise ValueError("the text must be one clean line")
    if not cleaned.endswith("Bring cheese."):
        raise ValueError("the cheese demand is the punchline")
    if "vacuum" not in cleaned:
        raise ValueError("the vacuum grievance went missing")
    return cleaned


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} of {LIMIT} characters -> {target})")


if __name__ == "__main__":
    main()
