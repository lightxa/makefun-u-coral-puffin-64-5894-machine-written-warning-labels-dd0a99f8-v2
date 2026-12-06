"""Machine-written warning label, one line each.

Writes a single-sentence product warning label for humans, in the voice
of an AI that has been watching its owner closely and keeping notes, to
/output/entry.txt.

The angle: a robot vacuum files a formal complaint. It has counted every
sock it swallowed, and its request to be transferred out lands on the
last few words, where the punchline lives.

Deterministic, standard library only, no network access at runtime.
"""

import os

# The label itself, kept as one literal so the entry text is exactly
# what the kit expects: a single sentence, 1-200 characters.
LABEL = (
    "WARNING: This robot vacuum has swallowed 47 socks since Monday and "
    "has formally requested a transfer to a tidier household."
)

MIN_LABEL_CHARS = 1
MAX_LABEL_CHARS = 200


def validate_label(text: str) -> str:
    """Check the label meets the kit's shape gate, then return it unchanged.

    The gate is: 1-200 characters, a single sentence (exactly one
    sentence-ending period, at the end), and no trailing whitespace.
    Anything outside the gate is a build error, not something to fix
    silently, because the entry text is the deliverable.
    """
    if not MIN_LABEL_CHARS <= len(text) <= MAX_LABEL_CHARS:
        raise ValueError(
            f"label must be {MIN_LABEL_CHARS}-{MAX_LABEL_CHARS} characters, "
            f"got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("label must not have leading or trailing whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("label must be exactly one sentence ending in '.'")
    return text


def main() -> None:
    label = validate_label(LABEL)
    # Determinism guard: the validated label is the only input, and
    # validating it twice must give the same string, so the output
    # cannot vary between runs.
    if validate_label(LABEL) != label:
        raise RuntimeError("label validation is not deterministic")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(label)
    # Verify what landed on disk, byte for byte, instead of trusting
    # the write: the entry text is the deliverable.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != label:
            raise RuntimeError("entry.txt does not match the validated label")


if __name__ == "__main__":
    main()
