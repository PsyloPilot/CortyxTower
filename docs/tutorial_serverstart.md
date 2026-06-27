01
PowerShell im Projekt‑Root öffnen
Wichtig
Der Tower muss im richtigen Arbeitsverzeichnis gestartet werden.

D:\code\CortyxTower

Stelle sicher, dass du NICHT im .venv‑Ordner bist

Stelle sicher, dass du NICHT in PyCharm startest

Du musst den Ordner sehen, in dem README.md liegt

02
Virtuelle Umgebung aktivieren
Damit uvicorn und alle Pakete gefunden werden.

.\.venv\Scripts\activate

Nach Aktivierung muss vorne stehen: (.venv)

Wenn nicht: falscher Ordner oder venv defekt

03
Tower starten (stabilste Methode)
Empfohlen
PowerShell liebt den python -m Aufruf, der immer funktioniert.

python -m uvicorn cortyxtower.main:app --reload --port 5000

Kein uvicorn‑Pfad nötig

Funktioniert immer, selbst wenn PATH kaputt wäre

Hot‑Reload funktioniert zuverlässig

04
Tower‑Status prüfen
Continue funktioniert nur, wenn der Tower erreichbar ist.

http://localhost:5000

Browser öffnen

Du solltest JSON sehen: { "status": "CortyxTower running" }

Wenn du das siehst → Tower läuft