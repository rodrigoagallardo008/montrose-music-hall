# Montrose Music Hall

A repeated musical phrase sets the rhythm of the façade at Montrose Boulevard and Welch Street. A diagonal mark becomes a horizontal panel, repeats in offset rows, and turns the corner.

![Studio axonometric of the screen](drawings/screen-axon.svg)

## Façade drawings

| Drawing | What to inspect |
| --- | --- |
| [Stretch](drawings/rule-stretch.svg) | A three-cell diagonal becomes a horizontal panel sequence. |
| [Superimpose](drawings/rule-overlay.svg) | Three vertically shifted fields overlap. |
| [Turn the corner](drawings/rule-turn.svg) | The courses continue across two adjacent planes. |
| [Screen axonometric](drawings/screen-axon.svg) | The projected panel edges retain their original vector paths. |

## SVG exporter

The [Python exporter](export_facade.py) reads the [original studio sheet](source/screen-concept.pdf) and writes four SVGs to `drawings/`. From the repository root, run with Python 3.12.

```bash
python -m pip install -r requirements.txt
python export_facade.py
```

The exporter reports `56 original panel marks; 1927 corner paths`.

[Portfolio](https://www.rodrigogallardo.com/montrose-music-hall)

**Studio team** · Rodrigo Gallardo and Maddie, University of Houston ARCH 4510, Fall 2021. The studio presentation credits the team as “Maddie & Rodrigo.”
