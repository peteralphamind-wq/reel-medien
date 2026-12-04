# Karussell-Vorlage (dunkles Design)

`render.js` baut die Folien als 1080 × 1350 JPG mit Playwright. Die Texte stehen in `<ordner>/texte.json` mit `tag` (oben rechts) und `slides`. Folienarten: `cover` (mit `path` für die goldene Linie), normale Folie (`kicker`, `h`, `it`, `p`, optional `num`), `quote`, `gold`, `cta` (mit Porträt und `btn`). Ein Beispiel ist `karussell/2026-12-autopilot/texte.json`.

    node karussell/_vorlage/render.js karussell/<jahr-monat>-<thema>

Logo und Porträt sind aus früheren Folien ausgeschnitten.
