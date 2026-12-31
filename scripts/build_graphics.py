#!/usr/bin/env python3
"""Build the monochrome, lightly animated SVG graphics used by README.md.

Run from anywhere: `python3 scripts/build_graphics.py`. Output goes to assets/.
Edit the data at the top (projects, toolbox, phrases) and run it again.
"""
import base64
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ASSETS = os.path.join(ROOT, "assets")

SANS = "-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
BORDER = "#30363d"
GREY = "#8b949e"

PHRASES = ["operating systems", "linux internals", "init systems", "desktop environments", "system software"]

FEATURED = [
    ("percent-linux", "irahax/percent-linux"),
    ("percent-shell", "irahax/percent-shell"),
    ("Aqua", "irahax/Aqua"),
    ("Prism", "irahax/Prism"),
]
MORE = [
    ("PRW", "irahax/PRW"),
    ("INTIUM", "irahax/INTIUM"),
    ("Percent-User-Repo", "irahax/Percent-User-Repo"),
    ("irahax.github.io", "irahax/irahax.github.io"),
]
TOOLBOX = [
    ("SYSTEMS", ["Linux", "Debian", "Shell"]),
    ("DISPLAY", ["Wayland", "X.Org", "Hyprland"]),
    ("LANGUAGES", ["Go", "Rust", "Python"]),
    ("WORKFLOW", ["Git", "GitHub"]),
]
SECTIONS = [
    ("about", "01", "About me"),
    ("projects", "02", "Featured projects"),
    ("more", "03", "More from the workshop"),
    ("toolbox", "04", "Toolbox"),
    ("activity", "05", "Activity"),
]


def svg(w, h, body, defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">'
        f"<defs>{defs}</defs>{body}</svg>\n"
    )


def t(x, y, s, size=14, fill="#ffffff", weight=400, anchor="start", family=SANS, spacing=0, extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}" {extra}>{s}</text>'
    )


DOTS = (
    '<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">'
    '<circle cx="1" cy="1" r="1" fill="#ffffff" fill-opacity="0.07"/></pattern>'
)


def slot(i, n):
    """keyTimes/values for an element visible only during slot i of n."""
    a, b = i / n, (i + 1) / n
    kt, vals = [], []
    if a > 0:
        kt.append(0)
        vals.append(0)
    kt += [a, a + 0.02, b - 0.02, b]
    vals += [0, 1, 1, 0]
    if b < 1:
        kt.append(1)
        vals.append(0)
    return ";".join(f"{k:.3f}" for k in kt), ";".join(str(v) for v in vals)


def hero():
    with open(os.path.join(ASSETS, "hero-bg.jpg"), "rb") as f:
        bg = base64.b64encode(f.read()).decode()
    w, h = 1280, 480
    defs = (
        DOTS
        + '<linearGradient id="vig" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#000" stop-opacity="0"/>'
        '<stop offset="0.5" stop-color="#000" stop-opacity="0.78"/>'
        '<stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
        + '<clipPath id="clip"><rect x="0" y="0" width="1280" height="480" rx="18"/></clipPath>'
    )
    body = (
        '<g clip-path="url(#clip)">'
        '<rect width="1280" height="480" fill="#000"/>'
        f'<image href="data:image/jpeg;base64,{bg}" x="0" y="0" width="1280" height="480" opacity="0.55"/>'
        '<rect width="1280" height="480" fill="url(#vig)"/>'
        '<rect width="1280" height="480" fill="url(#dots)"/>'
        "</g>"
        f'<rect x="0.5" y="0.5" width="1279" height="479" rx="18" stroke="{BORDER}"/>'
        '<circle cx="34" cy="32" r="6" fill="#ffffff" fill-opacity="0.9"/>'
        '<circle cx="56" cy="32" r="6" fill="#ffffff" fill-opacity="0.45"/>'
        '<circle cx="78" cy="32" r="6" fill="#ffffff" fill-opacity="0.2"/>'
        + t(1246, 37, "~/irahax", 14, GREY, anchor="end", family=MONO)
        + t(640, 232, "IrahaX", 112, weight=800, anchor="middle", spacing=10)
        + t(640, 282, "SYSTEMS ENGINEERING  &#183;  LINUX  &#183;  SOFTWARE", 17, "#b8b8b8", anchor="middle", spacing=5)
        + f'<path d="M520 312 H760" stroke="#ffffff" stroke-opacity="0.18"/>'
    )
    for i, phrase in enumerate(PHRASES):
        kt, vals = slot(i, len(PHRASES))
        body += (
            t(640, 360, f"&#8250; exploring {phrase}", 24, anchor="middle", family=MONO, extra='opacity="0"')
            .replace('opacity="0">', 'opacity="0">', 1)
            .replace(
                "</text>",
                f'<animate attributeName="opacity" values="{vals}" keyTimes="{kt}" dur="{3 * len(PHRASES)}s" repeatCount="indefinite"/></text>',
            )
        )
    return svg(w, h, body, defs)


def header(num, title):
    w, h = 860, 64
    tw = len(title) * 13 + 24
    body = (
        f'<rect x="0.5" y="0.5" width="859" height="63" rx="14" fill="#000" stroke="{BORDER}"/>'
        f'<rect x="14" y="14" width="42" height="36" rx="8" fill="#000" stroke="#444c56"/>'
        + t(35, 37, num, 14, "#ffffff", 600, "middle", MONO, 1)
        + t(72, 40, title, 24, weight=700, spacing=0.3)
        + f'<path d="M{72 + tw} 32 H836" stroke="url(#line)" stroke-width="1"/>'
        f'<circle r="3" cx="{72 + tw}" cy="32" fill="#fff"><animate attributeName="cx" values="{72 + tw};836;{72 + tw}" dur="6s" repeatCount="indefinite"/>'
        '<animate attributeName="opacity" values="0.9;0.15;0.9" dur="6s" repeatCount="indefinite"/></circle>'
    )
    defs = (
        '<linearGradient id="line" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#fff" stop-opacity="0.35"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
    )
    return svg(w, h, body, defs)


def card(num, name, repo):
    w, h = 480, 220
    defs = (
        DOTS
        + '<linearGradient id="fade" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#fff" stop-opacity="0.10"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
    )
    body = (
        f'<rect x="0.5" y="0.5" width="479" height="219" rx="16" fill="#000" stroke="{BORDER}"/>'
        '<rect x="0.5" y="0.5" width="479" height="219" rx="16" fill="url(#dots)"/>'
        '<rect x="0.5" y="0.5" width="479" height="219" rx="16" fill="url(#fade)"/>'
        '<rect x="24" y="24" width="112" height="24" rx="6" fill="#000" stroke="#444c56"/>'
        + t(38, 40, f"PROJECT / {num}", 11, "#aaaaaa", family=MONO, spacing=1.5)
        + '<circle cx="428" cy="52" r="22" stroke="#444c56" stroke-dasharray="3 5">'
        '<animateTransform attributeName="transform" type="rotate" from="0 428 52" to="360 428 52" dur="24s" repeatCount="indefinite"/></circle>'
        '<circle cx="428" cy="52" r="9" fill="#fff" fill-opacity="0.9"/>'
        '<circle cx="433" cy="48" r="9" fill="#000"/>'
        + t(24, 108, name, 30, weight=700, spacing=0.5)
        + t(24, 134, repo, 13, GREY, family=MONO)
        + '<rect x="24" y="162" width="168" height="34" rx="8" fill="#fff"/>'
        + t(44, 184, "View repository  &#8599;", 13, "#000", 600)
    )
    return svg(w, h, body, defs)


def compact(num, name, repo):
    w, h = 480, 96
    defs = DOTS
    body = (
        f'<rect x="0.5" y="0.5" width="479" height="95" rx="14" fill="#000" stroke="{BORDER}"/>'
        '<rect x="0.5" y="0.5" width="479" height="95" rx="14" fill="url(#dots)"/>'
        + t(24, 30, f"/ {num}", 11, "#aaaaaa", family=MONO, spacing=1.5)
        + t(24, 60, name, 22, weight=700)
        + t(24, 80, repo, 12, GREY, family=MONO)
        + '<circle cx="436" cy="48" r="20" stroke="#444c56"/>'
        + t(436, 55, "&#8599;", 20, "#fff", anchor="middle")
    )
    return svg(w, h, body, defs)


def toolbox():
    w = 860
    row_h = 56
    h = 24 + len(TOOLBOX) * row_h
    body = f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="#000" stroke="{BORDER}"/>'
    for r, (label, items) in enumerate(TOOLBOX):
        y = 16 + r * row_h
        body += t(24, y + 28, label, 12, GREY, family=MONO, spacing=2.5)
        x = 160
        for item in items:
            cw = len(item) * 9 + 36
            body += (
                f'<rect x="{x}" y="{y + 4}" width="{cw}" height="36" rx="18" fill="#080808" stroke="#3a3a3a"/>'
                f'<circle cx="{x + 18}" cy="{y + 22}" r="3" fill="#fff"/>'
                + t(x + 30, y + 27, item, 14, family=MONO, weight=600)
            )
            x += cw + 12
        if r < len(TOOLBOX) - 1:
            body += f'<path d="M24 {y + row_h - 8} H836" stroke="#fff" stroke-opacity="0.06"/>'
    return svg(w, h, body)


def footer():
    w, h = 1280, 170
    defs = DOTS
    body = (
        f'<rect x="0.5" y="0.5" width="1279" height="169" rx="18" fill="#000" stroke="{BORDER}"/>'
        '<rect x="0.5" y="0.5" width="1279" height="169" rx="18" fill="url(#dots)"/>'
        + t(640, 84, "Thanks for stopping by.", 40, weight=700, anchor="middle", spacing=1)
        + t(640, 128, "PATIENCE IS VIRTUE.", 15, "#b8b8b8", anchor="middle", family=MONO, spacing=7)
        + '<rect x="802" y="114" width="3" height="18" fill="#fff" opacity="0">'
        '<animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>'
    )
    return svg(w, h, body, defs)


def write(name, content):
    path = os.path.join(ASSETS, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", os.path.relpath(path, ROOT))


if __name__ == "__main__":
    write("hero.svg", hero())
    for key, num, title in SECTIONS:
        write(f"h-{key}.svg", header(num, title))
    for i, (name, repo) in enumerate(FEATURED, 1):
        write(f"card-{name.lower()}.svg", card(f"{i:02d}", name, repo))
    for i, (name, repo) in enumerate(MORE, 1):
        write(f"mini-{name.lower()}.svg", compact(f"{i:02d}", name, repo))
    write("toolbox.svg", toolbox())
    write("footer.svg", footer())
