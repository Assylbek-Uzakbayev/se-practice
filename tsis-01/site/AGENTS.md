# Portfolio project instructions

## Scope
Maintain a public learning portfolio in Kazakh, Russian and English. Keep private identifiers, credentials, unverified facts and other people’s details outside the site.

## Commands
Run `python build.py` from `site/` before checking generated pages. Use `python -m http.server 8000 --bind 127.0.0.1` for local verification.

## Conventions
Keep semantic HTML in the shared template and strings in UTF-8 JSON. Escape interpolated copy, keep GitHub links public and avoid third-party runtime packages.

## Acceptance criteria
All locale pages have a title, description, correct lang and readable navigation. Language switching preserves supported anchors. A visitor can browse without JavaScript. Check keyboard focus and widths down to 320 CSS pixels. Keep deployment to public HTTPS subject to account availability.
