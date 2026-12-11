"""Generate static locale pages from the single HTML template."""
from html import escape
import json
from pathlib import Path
from string import Template

site = Path(__file__).resolve().parent
template = Template((site / "src/page.html").read_text(encoding="utf-8"))
locales = {"kk": "Қазақша", "ru": "Русский", "en": "English"}


def build(language, target):
    data = json.loads((site / "src" / (language + ".json")).read_text(encoding="utf-8"))
    root = "" if target.parent == site else "../"
    links = []
    for code, label in locales.items():
        current = ' aria-current="page"' if code == language else ""
        links.append(
            f'<a href="{root}{code}/" hreflang="{code}" lang="{code}"{current}>{label}</a>'
        )
    values = {k: escape(v) for k, v in data.items() if isinstance(v, str)}
    values.update(
        root=root,
        locale_links="".join(links),
        overview_list="".join(f"<li>{escape(item)}</li>" for item in data["overview_steps"]),
        focus_list="".join(f"<li>{escape(item)}</li>" for item in data["focus_items"]),
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(template.substitute(values), encoding="utf-8")


if __name__ == "__main__":
    for code in locales:
        build(code, site / code / "index.html")
    build("kk", site / "index.html")
