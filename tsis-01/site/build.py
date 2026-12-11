"""Generate static locale pages and project case studies from HTML templates."""
from html import escape
import json
from pathlib import Path
from string import Template

site = Path(__file__).resolve().parent
templates = {
    name: Template((site / f"src/{name}.html").read_text(encoding="utf-8"))
    for name in ("page", "case")
}
locales = {"kk": "Қазақша", "ru": "Русский", "en": "English"}
projects = (
    ("print-quote", "Print Quote", "print-quote.png", "print_image_alt", 1100, 730,
     "https://github.com/Assylbek-Uzakbayev/se-practice/tree/sis-06/sis-06"),
    ("room-availability", "Room Availability", "room-check.png", "room_image_alt", 1280, 1296,
     "https://github.com/Assylbek-Uzakbayev/se-practice/pull/14"),
)


def locale_links(language, root, filename=""):
    links = []
    for code, label in locales.items():
        current = ' aria-current="page"' if code == language else ""
        links.append(
            f'<a href="{root}{code}/{filename}" hreflang="{code}" lang="{code}"{current}>{label}</a>'
        )
    return "".join(links)


def build(language, target):
    data = json.loads((site / "src" / (language + ".json")).read_text(encoding="utf-8"))
    root = "" if target.parent == site else "../"
    values = {k: escape(v) for k, v in data.items() if isinstance(v, str)}
    values.update(
        root=root,
        locale_links=locale_links(language, root),
        overview_list="".join(f"<li>{escape(item)}</li>" for item in data["overview_steps"]),
        focus_list="".join(f"<li>{escape(item)}</li>" for item in data["focus_items"]),
    )
    for number, project in enumerate(projects, 1):
        values[f"case_{number}_href"] = f"{root}{language}/{project[0]}.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(templates["page"].substitute(values), encoding="utf-8")
    if target.parent == site:
        return

    for number, project in enumerate(projects, 1):
        slug, app, asset, alt_key, width, height, source = project
        prefix = f"project_{number}"
        case = dict(
            values,
            locale_links=locale_links(language, root, slug + ".html"),
            case_title=values[prefix],
            case_tech=values[prefix + "_meta"],
            case_intro=values[prefix + "_copy"],
            case_problem=values[prefix + "_problem"],
            case_approach=values[prefix + "_approach"],
            case_result=values[prefix + "_result"],
            case_source_label=values[prefix + "_link"],
            case_alt=values[alt_key],
            case_app=app,
            case_image=asset,
            case_width=width,
            case_height=height,
            case_source=source,
        )
        (target.parent / (slug + ".html")).write_text(
            templates["case"].substitute(case), encoding="utf-8"
        )


if __name__ == "__main__":
    for code in locales:
        build(code, site / code / "index.html")
    build("kk", site / "index.html")
