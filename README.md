# Ariel — Portfolio

A static, multilingual portfolio for [AcideFluorhydrique](https://github.com/AcideFluorhydrique)

## Edit and preview

Project entries and interface text live in `scripts/build.py`.
French and Japanese project summaries live in `scripts/translations.py`.
After editing, regenerate the HTML with Python 3

```sh
python3 scripts/build.py
python3 -m http.server 8000
```

Open http://localhost:8000/ to preview the site.

Styles live in `assets/css/main.css` and the theme toggle in
`assets/js/theme.js`. Archived material is in `archived-web-assets/`.
