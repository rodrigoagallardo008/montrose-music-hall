# Montrose Music Hall

The street-facing screen of a music hall at Montrose Boulevard and Welch Street in Houston takes its pattern from a repeated musical phrase. A diagonal mark in the SongSim study becomes a horizontal panel. Copies of that field are offset vertically and carried around the corner.

## Façade drawings

The three rule diagrams read from left to right. Brick red identifies the geometry that changes. The axonometric shows how the repeated field fits the corner. The diagrams were prepared for the 2026 portfolio from the 2021 studio work. The source sheet records the original screen design.

| Drawing | What to inspect |
| --- | --- |
| [Stretch](drawings/rule-stretch.svg) | A three-cell diagonal becomes a horizontal panel sequence. |
| [Superimpose](drawings/rule-overlay.svg) | Three vertically shifted fields overlap. |
| [Turn the corner](drawings/rule-turn.svg) | The courses continue across two adjacent planes. |
| [Screen axonometric](drawings/screen-axon.svg) | The projected panel edges retain their original vector paths. |

![Studio axonometric of the screen](drawings/screen-axon.svg)

## Rebuild the drawings

The [two-page studio sheet](source/screen-concept.pdf) is the archived `SCREEN CONCEPT FINAL better.pdf`, stored here with a shorter name. Page one supplies 56 panel marks. Page two supplies the offsets and 1,927 paths of the corner drawing. The [Python exporter](export_facade.py) extracts those elements and writes four editable SVGs to `drawings/`.

Tested with Python 3.12 and pypdfium2 5.13.0. From the repository root, run

```bash
python -m pip install -r requirements.txt
python export_facade.py
```

The expected output is `56 original panel marks; 1927 corner paths`. The four regenerated SVGs were compared byte for byte with the portfolio’s façade drawing set.

**Studio team** · Rodrigo Gallardo and Maddie, University of Houston ARCH 4510, Fall 2021. The studio presentation credits the team as “Maddie & Rodrigo.”

[Illustrated project on Rodrigo Gallardo’s portfolio](https://www.rodrigogallardo.com/montrose-music-hall)
