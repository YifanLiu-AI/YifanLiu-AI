"""Render the GitHub profile from the text version. Uses only Python 3.10+."""

from __future__ import annotations

import argparse
import re
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
FULL = "https://github.com/YifanLiu-AI/YifanLiu-AI/blob/main/PROFILE_CONTENT.md"
BANNER = "assets/header-halftone-floating.svg"
ART = {
    "About": ("about", "About"),
    "Projects": ("projects", "Projects"),
    "Research and internship experience": ("experience", "Experience"),
}
TOOLS = "Try the tools"
HONORS = "Education and honors"
SECTIONS = ["About", "Projects", TOOLS, "Research and internship experience", HONORS]


def image(path: str, title: str) -> str:
    return f'<img src="{path}" alt="{escape(title)}" width="900">'


def render(source: str) -> str:
    """Use the same project paragraphs, names, results and links in both views."""
    intro, *parts = re.split(r"^## ([^\n]+)\n", source, flags=re.MULTILINE)
    headers = parts[::2]
    if headers != SECTIONS:
        raise ValueError(
            "Expected one section each in this order: " + ", ".join(SECTIONS)
        )
    body = dict(zip(headers, (text.strip() for text in parts[1::2])))
    if not all(body.values()):
        raise ValueError("Each section needs content")
    title, _, contact = intro.strip().partition("\n\n")
    if not title.startswith("# ") or "mailto:" not in contact:
        raise ValueError("Start with a name and contact links")
    for url in re.findall(r"\]\(([^)]+)\)", source):
        target = urlsplit(url)
        if not (
            (target.scheme == "https" and target.hostname)
            or (target.scheme == "mailto" and "@" in target.path)
        ):
            raise ValueError(f"Use a full HTTPS or email link: {url}")
    if "](https://github.com/YifanLiu-AI)" not in contact:
        raise ValueError("The text version needs a link to the GitHub profile")
    nav = re.sub(
        r"\[GitHub profile\]\(https://github.com/YifanLiu-AI\)",
        f"[Education and honors]({FULL}#education-and-honors) · [Text version]({FULL})",
        contact,
    )
    banner = image(BANNER, title[2:] + " — Robot learning and manipulation")
    result = [f"<p>{banner}</p>", nav]
    for name in SECTIONS[:-1]:
        if name == TOOLS:
            result.append("### " + name)
        else:
            slug, label = ART[name]
            result.append(image(f"assets/section-{slug}-compact.svg", label))
        result.append(body[name])
    return "\n\n".join(result) + "\n"


def check_assets(content: str, root: Path = ROOT) -> None:
    for name in re.findall(r'<img src="([^"]+)"', content):
        path = root / name
        if not path.is_file() or not path.stat().st_size:
            raise ValueError(f"Missing artwork: {name}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Check without writing files"
    )
    args = parser.parse_args()
    rendered = render((ROOT / "PROFILE_CONTENT.md").read_text(encoding="utf-8"))
    check_assets(rendered)
    readme = ROOT / "README.md"
    if args.check:
        if not readme.is_file() or readme.read_text(encoding="utf-8") != rendered:
            print("Update PROFILE_CONTENT.md, then run python3 scripts/profile.py")
            return 1
        print("Profile text and local artwork are in sync.")
    else:
        readme.write_text(rendered, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
