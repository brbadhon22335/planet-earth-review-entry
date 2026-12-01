"""One-Star Reviews of Planet Earth.

Writes one line: a 1-star review of Planet Earth, to /output/entry.txt.
Gate: UTF-8 text of 1 to 159 characters, not only white space.
"""

import os

LINE = (
    "One star: the 4.5-billion-year warranty expired, the landlord never "
    "answers complaints, and it still ships with mosquitoes."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 159, f"line is {len(text)} chars, gate is 1-159"
    assert text.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
