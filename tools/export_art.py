"""Export the site's pictures from the Rosty Journal's drawings (~/Developer/journals/rosty.py), so the site and the
printed journal look the same. Run it with the journals' venv after changing a drawing; the SVGs it writes are
committed, so the site itself builds with the standard library only:

    ~/Developer/journals/.venv/bin/python tools/export_art.py
"""
import os
import sys

JOURNALS = os.path.expanduser("~/Developer/journals")
sys.path.insert(0, JOURNALS)
import rosty  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "art")
ART = {
    "hero": rosty.cover_art,            # the counter at night: laptop, phone, Live QR stand
    "missed": rosty.notif_art,          # the phone of things that slipped
    "meet": rosty.meet_art,             # laptop and phone: the owner talking to Rosty
    "ask-menu": rosty.smart_phone_art,  # a customer asking the menu
    "art-code": rosty.smart_qr_art,     # an art QR code (it scans)
    "assistant": rosty.assistant_art,   # the business's site with its named assistant
    "day": rosty.timeline_art,          # a day with Rosty
    "apps": rosty.tiles_art,            # the app tiles
}

ICONS = {  # name: (glyph, gradient)
    "qr": ("qr", (rosty.VIOLET, rosty.PLUM)), "chat": ("chat", (rosty.FLAME, rosty.EMBER)),
    "loops": ("loops", ("#4C8DFF", "#2B4FC0")), "shield": ("shield", (rosty.TEAL, rosty.lq.DEEP)),
    "remote": ("remote", (rosty.VIOLET, rosty.PLUM)), "hand": ("hand", (rosty.VIOLET, rosty.PLUM)),
    "brain": ("brain", (rosty.VIOLET, rosty.PLUM)), "sales": ("sales", (rosty.VIOLET, rosty.PLUM)),
    "mic": ("mic", (rosty.FLAME, rosty.EMBER)), "star": ("star", (rosty.GOLD, "#E08A00")),
    "bots": ("bots", (rosty.VIOLET, rosty.PLUM)), "demos": ("demos", (rosty.FLAME, rosty.EMBER)),
    "cup": ("cup", (rosty.FLAME, rosty.EMBER)), "scissors": ("scissors", (rosty.VIOLET, rosty.PLUM)),
    "wrench": ("wrench", ("#4C8DFF", "#2B4FC0")), "bag": ("bag", ("#FF5C8A", "#C42E63")),
    "spray": ("spray", (rosty.TEAL, rosty.lq.DEEP)), "dumbbell": ("dumbbell", (rosty.GOLD, "#E08A00")),
    "calendar": ("calendar", ("#4C8DFF", "#2B4FC0")), "email": ("email", (rosty.TEAL, rosty.lq.DEEP)),
    "forms": ("forms", (rosty.GOLD, "#E08A00")), "check": ("check", (rosty.TEAL, rosty.lq.DEEP)),
    "clock": ("clock", (rosty.FLAME, rosty.EMBER)), "leads": ("leads", ("#FF5C8A", "#C42E63")),
}


def icon(glyph, grad):
    """A 64 px app-style tile, drawn exactly like the journal's."""
    return rosty.svg(72, 74, rosty.rdefs() + rosty.tile(4, 2, 64, glyph, grad))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, (g, grad) in ICONS.items():
        with open(os.path.join(OUT, "icon-" + name + ".svg"), "w", encoding="utf-8") as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n' + icon(g, grad))
    for name, fn in ART.items():
        body = fn()
        with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8") as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n' + body)
        print(name, len(body) // 1024, "KB")
