"""The Beans Told Me Everything"""

TEXT = "The beans told me what you did on Sunday, so today we are taking our time."

CANDIDATE_PATHS = [
    "/output/entry.txt",
    "./output/entry.txt",
]


def validate():
    if not TEXT:
        raise ValueError("TEXT must be non-blank")
    if len(TEXT) < 1 or len(TEXT) > 160:
        raise ValueError(f"TEXT length {len(TEXT)} out of range 1..160")


def write_entry(text):
    import os

    for path in CANDIDATE_PATHS:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w") as f:
                f.write(text + "\n")
            print(f"Wrote {len(text)} chars + newline to {path}")
            return
        except OSError:
            continue
    raise SystemExit("ERROR: could not write to any candidate path")


if __name__ == "__main__":
    validate()
    write_entry(TEXT)
