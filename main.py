"""One line from a phone battery at 3%, written to /output/entry.txt."""

import hashlib
import os

LINE = (
    "I'm at 3% because you spent me as a flashlight "
    "hunting the charger you were sitting on."
)

# Pinned so a stray edit to the line fails loudly instead of shipping.
EXPECTED_BYTES = 88
EXPECTED_SHA256 = "040fc52d4c37b7db0c67830c08f0f2b59e87e3f6c158f5529da147fb0ab53429"


def main() -> None:
    text = LINE + "\n"
    raw = text.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, f"byte count drifted: {len(raw)}"
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == EXPECTED_SHA256, f"output hash drifted: {digest}"
    assert len(LINE.split()) <= 25, "over the 25-word cap"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
