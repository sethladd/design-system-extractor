#!/usr/bin/env python3
"""
Convert extracted color data from rgba/rgb format to hex and group by semantic role.

Usage:
    python3 scripts/convert_colors.py <input_json> [output_json]

Input: JSON array of {color: "rgb(...)", count: N} objects (from the JS extraction)
Output: JSON with hex values, color descriptions, and suggested semantic groupings
"""

import json
import re
import sys
import colorsys


def rgba_to_hex(rgba_str):
    """Convert rgb(r,g,b) or rgba(r,g,b,a) to #RRGGBB or #RRGGBBAA."""
    match = re.match(r'rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)', rgba_str)
    if not match:
        return rgba_str  # Return as-is if not parseable

    r, g, b = int(match.group(1)), int(match.group(2)), int(match.group(3))
    a = float(match.group(4)) if match.group(4) else 1.0

    if a >= 1.0:
        return f'#{r:02x}{g:02x}{b:02x}'
    else:
        return f'#{r:02x}{g:02x}{b:02x}{int(a * 255):02x}'


def describe_color(hex_color):
    """Give a rough human-readable description of a color."""
    hex_color = hex_color.lstrip('#')[:6]
    r, g, b = int(hex_color[:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)

    # Treat low saturation as gray/neutral (s < 0.20 catches tinted grays like Tailwind gray-500)
    if s < 0.20:
        if v > 0.9:
            return "white"
        elif v < 0.15:
            return "black"
        else:
            return f"gray (lightness ~{int(v * 100)}%)"

    hue_names = [
        (15, "red"), (35, "orange"), (55, "yellow"), (80, "yellow-green"),
        (160, "green"), (190, "cyan"), (250, "blue"), (290, "purple"),
        (330, "pink"), (360, "red")
    ]

    name = "unknown"
    for threshold, n in hue_names:
        if h * 360 < threshold:
            name = n
            break

    prefix = ""
    if v < 0.4:
        prefix = "dark "
    elif s < 0.4:
        prefix = "muted "
    elif v > 0.85 and s > 0.7:
        prefix = "bright "

    return f"{prefix}{name}"


def suggest_role(hex_color, count, all_colors):
    """Suggest a semantic role based on color properties and frequency."""
    hex_clean = hex_color.lstrip('#')[:6]
    r, g, b = int(hex_clean[:2], 16), int(hex_clean[2:4], 16), int(hex_clean[4:6], 16)
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)

    # Low saturation = neutral/gray family (0.20 threshold catches tinted grays like #6b7280)
    if s < 0.20:
        if v > 0.95:
            return "background"
        elif v > 0.8:
            return "surface"
        elif v < 0.2:
            return "text-primary"
        elif v < 0.5:
            return "text-secondary"
        else:
            return "neutral"

    hue_deg = h * 360
    if 0 <= hue_deg < 15 or hue_deg >= 345:
        return "error/danger"
    elif 35 <= hue_deg < 55:
        return "warning"
    elif 80 <= hue_deg < 160:
        return "success"
    elif 190 <= hue_deg < 250:
        if count > 50:
            return "primary (candidate)"
        return "accent"

    return "accent"


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 convert_colors.py <input_json> [output_json]")
        sys.exit(1)

    with open(sys.argv[1]) as f:
        colors = json.load(f)

    results = []
    for item in colors:
        hex_val = rgba_to_hex(item['color'])
        results.append({
            'original': item['color'],
            'hex': hex_val,
            'count': item['count'],
            'description': describe_color(hex_val),
            'suggested_role': suggest_role(hex_val, item['count'], colors)
        })

    output = {'colors': results}

    if len(sys.argv) > 2:
        with open(sys.argv[2], 'w') as f:
            json.dump(output, f, indent=2)
        print(f"Written to {sys.argv[2]}")
    else:
        print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
