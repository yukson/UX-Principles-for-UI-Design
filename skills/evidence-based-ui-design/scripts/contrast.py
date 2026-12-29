#!/usr/bin/env python3
"""Calculate the WCAG 2.x contrast ratio between two opaque colors.

Usage: python contrast.py "#1a1a1a" "#ffffff"
"""
import re
import sys


def parse_hex(value):
    text = value.strip().lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{3}|[0-9a-fA-F]{6}", text):
        raise ValueError(f"Expected a 3- or 6-digit hex color, got {value!r}")
    if len(text) == 3:
        text = "".join(c * 2 for c in text)
    return [int(text[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def luminance(rgb):
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(first, second):
    a, b = luminance(parse_hex(first)), luminance(parse_hex(second))
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def main():
    if len(sys.argv) != 3:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        ratio = contrast(sys.argv[1], sys.argv[2])
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2
    # Truncate for display so a failing ratio is never shown as passing.
    print(f"Contrast: {int(ratio * 100) / 100:.2f}:1")
    for name, minimum in (("Normal text (AA)", 4.5),
                          ("Large text (AA)", 3.0),
                          ("UI components (AA)", 3.0)):
        print(f"{'PASS' if ratio >= minimum else 'FAIL'}  {name}, needs {minimum}:1")
    return 0


if __name__ == "__main__":
    sys.exit(main())
