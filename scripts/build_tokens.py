#!/usr/bin/env python3
"""Generate project/tokens.css from project/tokens.json.

With --check, fail if tokens.css is out of date. Both modes also check
the text sizes, the variables used in bundle.css and the color contrasts.
"""
import json
import re
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent / "project"

# (text, background, minimum ratio): 4.5 for text, 3 for large text and marks
CONTRASTS = [
    ("ink", "paper", 4.5), ("ink", "mist", 4.5), ("ink", "amber", 4.5),
    ("paper", "ink", 4.5), ("paper", "teal", 4.5), ("mist", "ink", 4.5),
    ("grey", "paper", 4.5), ("grey", "mist", 4.5), ("teal", "paper", 4.5),
    ("teal", "mist", 3), ("amber", "paper", 3), ("amber", "ink", 3),
]


def compile_css(tokens):
    out = [f"/* {tokens['name']} - generated from tokens.json */"]
    for font in tokens["type"]["fonts"]:
        out.append(
            f"@font-face {{ font-family: \"{font['family']}\"; src: url(\"{font['file']}\"); "
            f"font-weight: {font['weight']}; font-style: {font['style']}; }}"
        )
    out.append(":root {")
    for family in ("color", "shadow", "spacing", "radius", "size"):
        out += [f"  --{t['name']}: {t['value']};" for t in tokens[family]["tokens"]]
    out += [f"  --font-{k}: {v};" for k, v in tokens["type"]["families"].items()]
    out.append("}")
    for group in tokens["type"]["groups"]:
        for s in group["styles"]:
            out.append(
                f".{s['name']} {{ font-family: var(--font-{group['family']}); font-size: {s['fontSize']}; "
                f"line-height: {s['lineHeight']}; font-weight: {s['fontWeight']}; }}"
            )
    return "\n".join(out) + "\n"


def luminance(color):
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def find_errors(tokens, css):
    errors = []
    colors = {t["name"]: t["value"] for t in tokens["color"]["tokens"]}
    for text, background, minimum in CONTRASTS:
        ratio = contrast(colors[text], colors[background])
        print(f"{text} on {background}: {ratio:.2f} (min {minimum})")
        if ratio < minimum:
            errors.append(f"low contrast: {text} on {background}")

    sizes = {t["name"]: t["value"] for t in tokens["size"]["tokens"]}
    for group in tokens["type"]["groups"]:
        for style in group["styles"]:
            if sizes.get(style["name"].replace("text-", "size-")) != style["fontSize"]:
                errors.append(f"size mismatch: {style['name']}")

    bundle = (PROJECT / "components/bundle.css").read_text()
    defined = set(re.findall(r"(--[\w-]+):", css + bundle))
    errors += [f"undefined variable: {v}" for v in sorted(set(re.findall(r"var\((--[\w-]+)", bundle)) - defined)]
    return errors


def main():
    tokens = json.loads((PROJECT / "tokens.json").read_text())
    css = compile_css(tokens)
    target = PROJECT / "tokens.css"
    errors = find_errors(tokens, css)
    if "--check" not in sys.argv:
        target.write_text(css)
    elif not target.exists() or target.read_text() != css:
        errors.append("tokens.css is out of date")
    if errors:
        sys.exit("\n".join(errors))


if __name__ == "__main__":
    main()
