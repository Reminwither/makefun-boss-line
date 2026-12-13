"""Write the make.fun competition entry to disk.

Contract:
    Write ENTRY_TEXT verbatim to ``<output_dir>/entry.txt`` where ``output_dir``
    is the value of the ``MAKEFUN_OUTPUT_DIR`` environment variable, defaulting
    to ``/output``. Create the directory if it does not exist. Write bytes in
    UTF-8 with no trailing newline, so the file contains exactly ENTRY_TEXT and
    nothing else. Uses only the Python standard library.
"""

import os

ENTRY_TEXT = (
    "You presented my idea at the all-hands with your name on the slide; "
    "next time, steal the part where you understand it before Q&A."
)

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV_VAR = "MAKEFUN_OUTPUT_DIR"


def write_entry(output_dir: str) -> str:
    """Create ``output_dir`` and write the entry text to its ``entry.txt``.

    Args:
        output_dir: Directory in which to place ``entry.txt``.

    Returns:
        The full path of the file written.
    """
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(ENTRY_TEXT)
    return output_path


def main() -> None:
    output_dir = os.environ.get(OUTPUT_DIR_ENV_VAR, DEFAULT_OUTPUT_DIR)
    output_path = write_entry(output_dir)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {output_path}")


if __name__ == "__main__":
    main()
