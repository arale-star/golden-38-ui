"""Four HSV swatches plus opaque sRGB contrast checks. Standard library only."""
import argparse
import colorsys
import json
import math
import re
import sys

REEL = dict(main="#2477F2", accent="#B3F224", light="#A5C4F2", dark="#0E2D5C")
TURN = (3 - math.sqrt(5)) / 2
WHITE, BLACK = "#FFFFFF", "#000000"


def colour(value):
    if not re.fullmatch(r"#?(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})", value):
        raise argparse.ArgumentTypeError("Use opaque sRGB #RGB or #RRGGBB")
    digits = value.lstrip("#").upper()
    return "#" + (digits if len(digits) == 6 else "".join(c*2 for c in digits))


def rgb(code):
    return [b/255 for b in bytes.fromhex(code[1:])]


def hex_hsv(h, s, v):
    return "#" + "".join(f"{int(x*255+0.5):02X}" for x in colorsys.hsv_to_rgb(h % 1, s, v))


def derive(seed, literal=False):
    h, s, v = colorsys.rgb_to_hsv(*rgb(seed))
    return dict(main=seed, accent=hex_hsv(h-(0.38 if literal else TURN), s, v),
                light=hex_hsv(h, s*0.38, v), dark=hex_hsv(h, s, v*0.38))


def luminance(code):
    def linear(c):
        return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
    return sum(w*linear(c) for w, c in zip((0.2126, 0.7152, 0.0722), rgb(code)))


def ratio(a, b):
    lo, hi = sorted((luminance(a), luminance(b)))
    return (hi+0.05)/(lo+0.05)


def check(a, b):
    r = ratio(a, b)
    return dict(ratio=round(r, 4), normal_text=r >= 4.5, large_text_or_ui=r >= 3)


def build(swatches):
    warnings = []
    if len(set(swatches.values())) < 4:
        warnings.append("Repeated swatches. Keep the seed and use a separate colour or shape cue for emphasis.")
    elif ratio(swatches["main"], swatches["accent"]) < 3:
        warnings.append("Main and accent have less than 3:1 contrast. Separate adjacent controls with a contrasting edge.")
    tokens = dict(swatches)
    pairs = {}
    for role, fill in swatches.items():
        # Keep the dark brand ink where legible, otherwise fall back to neutral ink.
        ink = next(c for c in (swatches["dark"], WHITE, BLACK) if ratio(c, fill) >= 4.5)
        tokens["on-"+role] = ink
        pairs[role] = check(ink, fill)
    return dict(tokens=tokens, label_checks=pairs, warnings=warnings)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--seed", type=colour)
    group.add_argument("--reel", action="store_true", help="Use the four published swatches verbatim")
    group.add_argument("--check", nargs=2, type=colour, metavar=("INK", "FILL"))
    p.add_argument("--literal", action="store_true", help="Rotate by exactly 38 percent of a turn")
    p.add_argument("--format", choices=["css", "json"], default="json")
    args = p.parse_args()
    if args.literal and not args.seed:
        p.error("--literal requires --seed")
    if args.check:
        if args.format != "json":
            p.error("--check supports JSON only")
        print(json.dumps(check(*args.check)))
        return
    result = build(REEL if args.reel else derive(args.seed, args.literal))
    if args.format == "css":
        for warning in result["warnings"]:
            print(warning, file=sys.stderr)
        print(":root {")
        for key, value in result["tokens"].items():
            print(f"  --g38-{key}: {value};")
        print("}")
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
