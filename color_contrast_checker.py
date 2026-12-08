#!/usr/bin/env python3
"""Colour Contrast Checker - WCAG contrast ratios for text colours.

Given a foreground and a background colour (hex, e.g. #1A1A1A), compute
the WCAG 2.1 contrast ratio and say whether the pair passes AA / AAA
for normal and large text. Also suggests a fix when a pair fails.

Usage:
    python3 color_contrast_checker.py #1a1a1a #ffffff
    python3 color_contrast_checker.py 000000 ffffff
    python3 color_contrast_checker.py #ff0000 #ffffff --suggest
"""

import argparse
import re
import sys

HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def parse_hex(text):
    """Parse a hex colour into an (r, g, b) tuple of 0-255 ints."""
    match = HEX_RE.match(text.strip())
    if not match:
        raise ValueError(f"Not a valid hex colour: {text!r} "
                         "(use e.g. #1A2B3C or 1A2B3C)")
    value = match.group(1)
    if len(value) == 3:
        value = "".join(ch * 2 for ch in value)
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def relative_luminance(rgb):
    """Relative luminance of an sRGB colour, per WCAG 2.1."""
    def channel(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg, bg):
    """WCAG contrast ratio between two RGB colours (1.0 - 21.0)."""
    lum_fg = relative_luminance(fg)
    lum_bg = relative_luminance(bg)
    lighter, darker = max(lum_fg, lum_bg), min(lum_fg, lum_bg)
    return (lighter + 0.05) / (darker + 0.05)


def verdict(ratio, threshold):
    return "PASS" if ratio >= threshold else "FAIL"


def suggest_fix(fg, bg):
    """Suggest a darker/lighter foreground that would pass AA (4.5:1)."""
    lum_bg = relative_luminance(bg)
    # Try pure black and pure white foregrounds and report the better one.
    best = None
    for candidate in ((0, 0, 0), (255, 255, 255)):
        ratio = contrast_ratio(candidate, bg)
        if best is None or ratio > best[1]:
            best = (candidate, ratio)
    name = "black (#000000)" if best[0] == (0, 0, 0) else "white (#FFFFFF)"
    return (f"Suggestion: {name} on this background gives "
            f"{best[1]:.2f}:1 ({verdict(best[1], 4.5)} AA normal text).")


def main():
    parser = argparse.ArgumentParser(
        description="Check WCAG contrast between two hex colours.")
    parser.add_argument("foreground", nargs="?",
                        default="#1a1a1a", help="Foreground hex, e.g. #1A1A1A")
    parser.add_argument("background", nargs="?",
                        default="#ffffff", help="Background hex, e.g. #FFFFFF")
    parser.add_argument("--suggest", action="store_true",
                        help="Suggest a foreground colour that passes AA")
    args = parser.parse_args()

    try:
        fg = parse_hex(args.foreground)
        bg = parse_hex(args.background)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    ratio = contrast_ratio(fg, bg)
    print(f"Foreground: #{fg[0]:02X}{fg[1]:02X}{fg[2]:02X}  "
          f"Background: #{bg[0]:02X}{bg[1]:02X}{bg[2]:02X}")
    print(f"Contrast ratio: {ratio:.2f}:1")
    print(f"  AA  normal text (4.5:1): {verdict(ratio, 4.5)}")
    print(f"  AA  large text  (3.0:1): {verdict(ratio, 3.0)}")
    print(f"  AAA normal text (7.0:1): {verdict(ratio, 7.0)}")
    print(f"  AAA large text  (4.5:1): {verdict(ratio, 4.5)}")
    if args.suggest and ratio < 4.5:
        print(suggest_fix(fg, bg))


if __name__ == "__main__":
    main()
