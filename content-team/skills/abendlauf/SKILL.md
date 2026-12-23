---
name: abendlauf
description: "Täglicher Lauf des Content-Teams: Freigaben einplanen, Änderungswünsche umsetzen, neue Beiträge für die Content-Zentrale bauen. Verwenden bei «Abendlauf», «Content-Team starten», «neue Beiträge» oder wenn Peter ein Rohvideo schickt."
---

# Abendlauf

Peter gibt am Morgen alles in rund 20 Minuten frei. Darum liegen nie mehr als fünf offene Beiträge in der Zentrale.

Vorbereitung: `ueber-uns.md` und `zentrale.md` lesen, dann `posts`, `lernen`, `antworten` und `ideen` laden. Die Aufgabe jedes Agenten steht in `agents/<name>.md`. Gibt es das Agent-Werkzeug, startest du den Agenten damit, sonst arbeitest du seine Datei selbst ab. Jeder bekommt das Ergebnis des vorherigen mit.

1. **Lea** plant alles mit Status `ja` ein.
2. **Luca**, **Mia**, **Reto** oder **Timo** setzen die Wünsche bei Status `aendern` um.
3. Liegen schon fünf oder mehr Beiträge offen, geht es bei Schritt 8 weiter.
4. **Nora** sucht, was läuft.
5. **Luca** schreibt: jeden zweiten Tag ein Skript, dazu den Text für Schritt 6.
6. **Mia** baut ein Karussell, wenn in den letzten drei Tagen keines dazukam.
7. **Reto** schneidet neue Rohvideos (zuerst Skripte mit `status: aufgenommen` und `rohvideo` aus der Zentrale), **Timo** baut das Test-Reel des Tages.
8. **Jan** prüft die Stichwörter.
9. Medien auf den Branch `claude/content-team` von `reel-medien` laden, damit Metricool sie holen kann. Der Ordner ist öffentlich: nur fertige Beiträge, nie Rohvideos, Kundendaten oder Notizen. Links nach dem Muster `https://raw.githubusercontent.com/peteralphamind-wq/reel-medien/claude/content-team/medien/<ordner>/<datei>` und jeden einmal abrufen.
10. Jeden neuen Beitrag in der Zentrale zurücklesen und gegen `ueber-uns.md` prüfen.

Am Schluss ein bis drei Sätze an Peter: was wartet, was fehlt. Hat sich nichts geändert, genügt ein Satz.

Fällt ein Werkzeug aus, arbeiten die anderen weiter. Der betroffene Agent trägt `blockiert: true` und den Grund ein.
