# Personal learning portfolio

From this folder, run `python build.py` and then `python -m http.server 8000 --bind 127.0.0.1`. Open http://127.0.0.1:8000. The root serves Kazakh. Standalone routes are `/kk/`, `/ru/` and `/en/`.

The deployable files are the root `index.html` plus `kk/`, `ru/`, `en/` and `assets/`. Upload only those items to the selected domain’s `htdocs` folder. The site uses relative URLs, a shared CSS file and a small anchor helper. It stores no credentials, visitor inputs or preferences. The public GitHub profile provides contact.

Update the three UTF-8 locale dictionaries in `src/` together and rebuild. Project content is credited to the public coursework links. All original layout uses system fonts.
