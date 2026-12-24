---
name: abendlauf
description: "Täglicher Lauf des Content-Teams: Freigaben einplanen, Änderungswünsche umsetzen, neue Beiträge für die Content-Zentrale bauen. Verwenden bei «Abendlauf», «Content-Team starten», «neue Beiträge» oder wenn Peter ein Rohvideo schickt."
---

# Abendlauf

Peter gibt am Morgen alles in rund 20 Minuten frei. Darum liegen nie mehr als fünf offene Beiträge in der Zentrale.

Vorbereitung: `ueber-uns.md` und `zentrale.md` lesen, dann `posts`, `lernen`, `antworten` und `ideen` laden. Die Aufgabe jedes Agenten steht in `agents/<name>.md`.

Du bist die Leitung und machst die Aufgaben der Agenten nie selbst. Jeden Agenten startest du als eigenen Subagent mit dem Agent-Werkzeug, `subagent_type` ist sein Name (`nora`, `luca` usw.). Kennt das Werkzeug den Namen nicht, nimmst du `general-purpose` und gibst als Auftrag: «Lies content-team/agents/<name>.md und arbeite genau das ab.» Starte sie nacheinander, warte jeweils auf das Ergebnis und gib es dem nächsten wörtlich mit. Wer an diesem Tag nichts zu tun hat, wird nicht gestartet.

Bestellt Peter im Chat etwas Einzelnes, zum Beispiel ein Skript, startest du nur die Agenten, die es dafür braucht, und danach die Prüfung aus Schritt 10.

1. **Lea** plant alles mit Status `ja` ein.
2. **Luca**, **Mia**, **Reto** oder **Timo** setzen die Wünsche bei Status `aendern` um.
3. Liegen schon fünf oder mehr Beiträge offen, geht es bei Schritt 8 weiter.
4. **Nora** sucht, was läuft.
5. **Luca** schreibt: jeden zweiten Tag ein Skript, davon ein bis zwei pro Woche als geführte Übung, dazu den Text für Schritt 6.
6. **Mia** baut ein Karussell, wenn in den letzten drei Tagen keines dazukam.
7. **Reto** schneidet neue Rohvideos (zuerst Skripte mit `status: aufgenommen` und `rohvideo` aus der Zentrale), **Timo** baut das Test-Reel des Tages.
8. **Jan** prüft die Stichwörter.
9. Medien auf den Branch `claude/content-team` von `reel-medien` laden, damit Metricool sie holen kann. Der Ordner ist öffentlich: nur fertige Beiträge, nie Rohvideos, Kundendaten oder Notizen. Links nach dem Muster `https://raw.githubusercontent.com/peteralphamind-wq/reel-medien/claude/content-team/medien/<ordner>/<datei>` und jeden einmal abrufen.
10. **Prüfung:** Ein frischer Subagent (`general-purpose`), der nichts davon geschrieben hat, liest jeden neuen Beitrag aus der Zentrale und prüft ihn gegen `ueber-uns.md` und die Datei des zuständigen Agenten. Er ändert nichts und meldet nur Verstösse mit Textstelle. Die Mängel behebt der zuständige Agent, höchstens eine Runde. Was danach offen ist, steht im Schlussbericht.

Am Schluss ein bis drei Sätze an Peter: was wartet, was fehlt. Hat sich nichts geändert, genügt ein Satz.

Fällt ein Werkzeug aus, arbeiten die anderen weiter. Der betroffene Agent trägt `blockiert: true` und den Grund ein.
