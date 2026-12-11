# MeinAdmin – Website

Static site for GitHub Pages: Support/FAQ, Datenschutz (DE/EN), Nutzungsbedingungen (DE/EN).

The texts come from the app repository (one source of truth):

```
python3 tools/export_from_app.py ../meinadmin-app   # privacy, terms, FAQ -> data/*.json
python3 tools/build.py                              # data/*.json -> *.html
```

Dates and contact data: `data/meta.json`.
