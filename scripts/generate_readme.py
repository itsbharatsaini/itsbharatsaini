"""Generate README.md from profile.yml."""

from pathlib import Path
from urllib.parse import quote
import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
PROFILE_PATH = ROOT_DIR / "profile.yml"
README_PATH = ROOT_DIR / "README.md"


def build_badge_url(name: str, logo: str, icon_color: str, theme: dict) -> str:
    """Build a uniform shields.io badge URL with actual icon + name."""
    label = quote(name)
    bg_color = theme.get("bg_color", "1E293B")
    style = theme.get("style", "flat-square")
    logo_slug = quote(logo)
    return (
        f"https://img.shields.io/badge/{label}-{bg_color}"
        f"?style={style}&logo={logo_slug}&logoColor={icon_color}"
    )


def build_header(header: dict) -> str:
    """Build the centered header section without social links."""
    greeting = header["greeting"]
    subtitle = header["subtitle"]
    return (
        '<div align="center">\n'
        f"  <h1>{greeting}</h1>\n"
        f"  <p><b>{subtitle}</b></p>\n"
        "</div>"
    )


def build_about(about: dict) -> str:
    """Build the About Me section."""
    lines = ["### 💫 About Me", "", about["summary"], ""]
    for item in about.get("focus", []):
        lines.append(f"- {item['icon']} **{item['label']}:** {item['text']}")
    return "\n".join(lines)


def build_highlights(highlights: list) -> str:
    """Build the Key Highlights & Impact section."""
    if not highlights:
        return ""
    lines = ["### 🚀 Key Impact & Projects", ""]
    for item in highlights:
        title = item["title"]
        if item.get("url"):
            title = f"[{title}]({item['url']})"
        lines.append(f"- **{title}:** {item['detail']}")
    return "\n".join(lines)


def build_tech_stack(tech_stack: list, theme: dict) -> str:
    """Build a uniform categorized Tech Stack table with icon + name badges."""
    lines = [
        "### 🛠️ Tech Stack",
        "",
        "| Category | Tools & Platforms |",
        "| :--- | :--- |",
    ]
    for row in tech_stack:
        badges = []
        for item in row.get("items", []):
            badge_url = build_badge_url(
                item["name"], item["logo"], item.get("icon_color", "FFFFFF"), theme
            )
            badges.append(
                f'<img src="{badge_url}" height="22" alt="{item["name"]}" />'
            )
        lines.append(f"| **{row['category']}** | {' '.join(badges)} |")
    return "\n".join(lines)


def build_certifications(certifications: list) -> str:
    """Build the Certifications section with optional verification links."""
    if not certifications:
        return ""
    lines = ["### 🏆 Certifications", ""]
    for cert in certifications:
        if isinstance(cert, dict):
            name = cert["name"]
            url = cert.get("url", "").strip()
            lines.append(f"- [{name}]({url})" if url else f"- {name}")
        else:
            lines.append(f"- {cert}")
    return "\n".join(lines)


def build_connect(connect: list, theme: dict) -> str:
    """Build the Let's Connect section using circular/official colorful icons."""
    active_links = [item for item in connect if item.get("url")]
    if not active_links:
        return ""

    icons = []
    for item in active_links:
        if item.get("adaptive_logo"):
            slug = quote(item["adaptive_logo"])
            dark_src = f"https://cdn.simpleicons.org/{slug}/FFFFFF"
            light_src = f"https://cdn.simpleicons.org/{slug}/1E293B"
            img_html = (
                f'<picture>'
                f'<source media="(prefers-color-scheme: dark)" srcset="{dark_src}" />'
                f'<img src="{light_src}" width="26" height="26" alt="{item["name"]}" />'
                f"</picture>"
            )
        else:
            if item.get("icon"):
                icon_src = item["icon"]
            else:
                domain = quote(item["domain"])
                icon_src = f"https://www.google.com/s2/favicons?domain={domain}&sz=64"
            img_html = f'<img src="{icon_src}" width="26" height="26" alt="{item["name"]}" />'

        icons.append(f'<a href="{item["url"]}" title="{item["name"]}">{img_html}</a>')

    lines = [
        "### 🤝 Let's Connect",
        "",
        '<p align="left">',
        "  " + "&nbsp;&nbsp;&nbsp;\n  ".join(icons),
        "</p>",
    ]
    return "\n".join(lines)


def generate_readme(profile: dict) -> str:
    """Assemble all sections into the final README markdown."""
    theme = profile.get("badge_theme", {})
    sections = [
        "<!-- Auto-generated from profile.yml via scripts/generate_readme.py. Do not edit manually. -->",
        build_header(profile["header"]),
        "---",
        build_about(profile["about"]),
        "---",
        build_highlights(profile.get("highlights", [])),
        "---",
        build_tech_stack(profile.get("tech_stack", []), theme),
        "---",
        build_certifications(profile.get("certifications", [])),
        "---",
        build_connect(profile.get("connect", []), theme),
    ]
    non_empty = [section for section in sections if section]
    return "\n\n".join(non_empty) + "\n"


def main() -> None:
    """Load profile.yml and write README.md."""
    with PROFILE_PATH.open("r", encoding="utf-8") as f:
        profile = yaml.safe_load(f)

    content = generate_readme(profile)
    README_PATH.write_text(content, encoding="utf-8")
    print(f"Generated {README_PATH.name} successfully.")


if __name__ == "__main__":
    main()
