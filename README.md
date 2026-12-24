# Nightpulse

Zehn animierte Anime-Motive wechseln alle zehn Sekunden. Nach 100 Sekunden beginnt die nächste Runde.

Die GIF-Vorschau zeigt pro Szene einen kurzen Ausschnitt. Die erste Szene im Terminal enthält einen Blitz. Mit `--no-flash` bleibt der Himmel dunkel.

![Zehn Szenen von der Neonstadt bis zum sommerlichen Weizenfeld](preview.gif)

## Starten

Unter Linux oder macOS mit Python 3.8+, curl und einem UTF-8-Terminal mit Truecolor. Für mehr Details das Fenster auf mindestens 140 Spalten und 35 Zeilen vergrößern.

```sh
curl -fsSL https://raw.githubusercontent.com/Pikaswelt/nightpulse/4e78ea99dcf4754143c389158120d3dd6b1a082e/nightpulse.py | python3 -
```

Der Befehl führt die [fest verlinkte Python-Datei](https://github.com/Pikaswelt/nightpulse/blob/4e78ea99dcf4754143c389158120d3dd6b1a082e/nightpulse.py) direkt aus. **Strg+C** beendet die Animation und stellt den Terminalbildschirm wieder her.

Für einen Durchlauf ohne Blitz die Datei erst herunterladen und prüfen.

```sh
curl -fsSLO https://raw.githubusercontent.com/Pikaswelt/nightpulse/4e78ea99dcf4754143c389158120d3dd6b1a082e/nightpulse.py
python3 nightpulse.py --no-flash --seconds 100
```

## Technik

Die zehn mit Imagegen erstellten Motive stecken als komprimierte Bilder mit jeweils 224 × 112 Pixeln im Skript. Python zeichnet Augenlid, Schal, Regen und Licht bei bis zu 24 Bildern pro Sekunde. Jede Terminalzelle zeigt mit dem Zeichen `▀` zwei übereinanderliegende Pixel.

Für die Entwicklung im geklonten Repository führt `python3 -m unittest` die Tests aus. Mit installiertem Pillow baut `python3 build.py` aus `courier.png` und `atlas.png` die eingebetteten Bilddaten und die GIF-Vorschau neu.
