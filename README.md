# Nightpulse

Eine Kurierin über den Dächern der Stadt. Acht Sekunden Anime im Dauerregen, live im Terminal.

**Die Vorschau enthält einen kurzen Blitz.** Mit `--no-flash` bleibt der Himmel dunkel.

![Anime-Kurierin mit rotem Schal im nächtlichen Regen](preview.gif)

## Starten

Unter Linux oder macOS mit Python 3.8+, curl und einem UTF-8-Terminal mit Truecolor. Für mehr Details das Fenster auf mindestens 140 Spalten und 35 Zeilen vergrößern.

```sh
curl -fsSL https://raw.githubusercontent.com/Pikaswelt/nightpulse/bf1329edd323f2f7fd84a6e5484c6d2542919857/nightpulse.py | python3 -
```

Der Befehl führt die [fest verlinkte Python-Datei](https://github.com/Pikaswelt/nightpulse/blob/bf1329edd323f2f7fd84a6e5484c6d2542919857/nightpulse.py) direkt aus. **Strg+C** beendet die Animation und stellt den Terminalbildschirm wieder her.

Für einen Durchlauf ohne Blitz die Datei erst herunterladen und prüfen.

```sh
curl -fsSLO https://raw.githubusercontent.com/Pikaswelt/nightpulse/bf1329edd323f2f7fd84a6e5484c6d2542919857/nightpulse.py
python3 nightpulse.py --no-flash --seconds 8
```

## Technik

Das mit Imagegen erstellte Motiv steckt als komprimierte Farbpalette mit 224 × 112 Pixeln im Skript. Python zeichnet Augenlid, Schal, Regen und Licht bei bis zu 24 Bildern pro Sekunde. Jede Terminalzelle zeigt mit dem Zeichen `▀` zwei übereinanderliegende Pixel.

Für die Entwicklung im geklonten Repository führt `python3 -m unittest` die Tests aus. Mit installiertem Pillow baut `python3 build.py` aus `courier.png` die eingebetteten Bilddaten und die GIF-Vorschau neu.
