# Rosty site

The public website of Rosty: AI that works for local business (named assistants, routines that run themselves,
and smart Live QR codes). GitHub Pages serves the repo root from `main`.

- `python3 tools/build.py` writes every page (standard library only, Python 3.9+).
- `tools/export_art.py` exports the pictures from the Rosty Journal's drawings into `assets/art/` (run it with the
  journals' virtual environment; the SVGs are committed).
- Prices live in `tools/build.py` (`ROSTY_PLANS`, `QR_PLANS`); keep them the same as the printed journals.
- No personal details on this site: business contact details only when the owner provides them.
