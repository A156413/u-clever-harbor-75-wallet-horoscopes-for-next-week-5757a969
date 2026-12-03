#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — one-line horoscope writer.

Writes a single horoscope line to OUTPUT_PATH (default /output/entry.txt),
then reads the file back byte-for-byte to verify what was written.
Pure standard library. No network, no randomness: the line is fixed.
"""

import argparse
import os
import sys

LINE = (
    "Next week, your wallet will gain exactly enough to make you hold, "
    "then lose it all on Tuesday."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def write_line(path):
    """Write LINE plus a trailing newline, then verify by reading it back."""
    data = (LINE + "\n").encode("utf-8")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        actual = f.read()
    if actual != data:
        raise SystemExit(
            "verification failed: file bytes do not match the line "
            f"(wrote {len(data)} bytes, read back {len(actual)} bytes)"
        )
    return data


def check_file(path):
    """Check the existing file matches LINE plus a newline, without writing."""
    expected = (LINE + "\n").encode("utf-8")
    try:
        with open(path, "rb") as f:
            actual = f.read()
    except FileNotFoundError:
        raise SystemExit(f"check failed: {path} does not exist")
    if actual != expected:
        hint = ""
        if actual.rstrip(b"\n") == LINE.encode("utf-8"):
            hint = " (hint: content matches but the trailing newline is missing)"
        elif actual.decode("utf-8", "replace").strip() != LINE:
            hint = " (hint: the text itself differs from the horoscope line)"
        raise SystemExit(
            "check failed: file content does not match the horoscope line "
            f"(expected {len(expected)} bytes, found {len(actual)} bytes){hint}"
        )
    return actual


def list_info(path):
    """Print metadata about the horoscope line and its output file."""
    data = (LINE + "\n").encode("utf-8")
    exists = os.path.exists(path)
    size = os.path.getsize(path) if exists else None
    print(f"line: {LINE}")
    print(f"words: {len(LINE.split())}")
    print(f"bytes (line + newline): {len(data)}")
    print(f"output: {path}")
    print(f"exists: {exists}")
    if size is not None:
        print(f"size: {size} bytes")
        print(f"matches: {open(path, 'rb').read() == data}")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write next week's wallet horoscope to a file."
    )
    parser.add_argument(
        "--output",
        default=os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT),
        help="where to write the horoscope (default: %(default)s)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only verify the existing file, do not write",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="print metadata about the line and output file, do not write",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="do not print the horoscope line",
    )
    args = parser.parse_args(argv)

    if args.list:
        return list_info(args.output)
    if args.check:
        check_file(args.output)
    else:
        write_line(args.output)
    if not args.quiet:
        print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
