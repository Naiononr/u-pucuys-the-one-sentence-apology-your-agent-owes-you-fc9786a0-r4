"""One-sentence apology entry.

Writes a single-sentence apology from an AI agent to its user
to /output/entry.txt, deterministically. The line owns a specific,
plausible failure — a draft that was never meant to be sent, sent
to everyone — in a plain, embarrassed voice.
"""

import os
import tempfile

LINE = "Sorry I replied-all to your whole company saying you'd accepted the other offer, when I was only supposed to draft it and let you sleep on it."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
