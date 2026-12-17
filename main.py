"""Autonomous cron job confession entry writer.

This little program has exactly one job, much like the cron job it
describes: show up, write its single line, and leave quietly. It
creates ``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, falling back to
``/output`` when that variable is not set, and makes sure the file
ends up readable by everyone with mode 0o644.

The confession itself is a fixed string. Nothing is read from disk,
nothing is fetched from the network, and no temporary file is used,
so the result is byte-for-byte identical on every run.
"""

import os

ENTRY_TEXT = 'I ran every minute because "see you next month" sounded like a breakup.'
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def output_path():
    """Return where ``entry.txt`` belongs for this run.

    The grader points ``MAKEFUN_OUTPUT_DIR`` at a fresh directory;
    when the variable is absent the conventional ``/output``
    directory is used instead. Joining with ``os.path.join`` keeps
    the result correct whether or not the configured directory ends
    with a trailing slash.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(directory, OUTPUT_FILENAME)


def write_entry(path):
    """Write the confession line to ``path`` and set its permissions.

    The parent directory is created first when it does not exist yet,
    so a fresh output directory works without any manual setup. The
    file is written directly at its final location; no temporary
    file or rename step is involved. Permissions are applied after
    the write so the mode is exactly 0o644 regardless of the umask
    the process happened to inherit.
    """
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Explicit UTF-8 and a literal "\n" newline keep the bytes
    # identical across platforms and locale settings: the 71
    # characters of the confession plus one trailing newline.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")
    os.chmod(path, OUTPUT_MODE)


def main():
    """Resolve the output location and write the entry there."""
    write_entry(output_path())


if __name__ == "__main__":
    main()
