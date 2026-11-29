"""World News in One Image - 29 November 2026.

The finished 1024x1024 infographic is stored in this repository as
entry.png. This program only copies it into the output directory, using
nothing but the Python standard library, so it runs in any Python 3.13
environment without third-party packages.
"""

import os
import shutil
from pathlib import Path

# The picture lives beside this file. Find it from this file's own
# location, never from the working directory: the grader starts the
# program with working directory /.
HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; fall back to a local folder
    # named out when running by hand.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    # Create the directory when it is missing. The directory itself is
    # never removed; only the file inside it is written.
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    main()
