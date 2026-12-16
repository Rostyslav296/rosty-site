"""Build the Rosty site: every page is written from here into the repo root, which Cloudflare serves (worker.js, deploy.sh;
GitHub Pages could take over again at any time: the same files, main, /).

Standard library only, Python 3.9 compatible (no backslashes inside f-string expressions). Pictures come from
tools/export_art.py (the Rosty Journal's drawings). Prices are the CEO's (2026-12-12). Nothing personal goes on
this site but the business contact details he gave on 2026-12-12 (CONTACT below): no names or addresses.

    python3 tools/build.py
"""
import html
import json
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://rostyai.com/"            # Rosty's domain since 2026-12-12 (Cloudflare; CNAME is GitHub Pages', kept for a quick way back)
DOMAIN = "rostyai.com"
# The business contact details he gave for the site (2026-12-12). The email comes from his environment when he
# builds (ROSTY_CONTACT_EMAIL): a privacy guard keeps it out of what Claude Code runs. Without it, pages show the phone.
EMAIL = os.environ.get("ROSTY_CONTACT_EMAIL", "").strip()
PHONE = "(864) 824-1536"
TEL = "+18648241536"
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ""
FOOT_REACH = f'<a href="tel:{TEL}">{PHONE}</a>' + (f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else "")
CONTACT_TICKS = ([f"Email: {MAIL}"] if EMAIL else []) + [f'Call or text: <a href="tel:{TEL}">{PHONE}</a>',
                                                         f'Web: <a href="https://rostyai.com/">rostyai.com</a>']
HELP_LINE = f'Text or call your Rosty rep, or us at <a href="tel:{TEL}">{PHONE}</a>' + (f"; email {MAIL}." if EMAIL else ".")
ASK_LINE = (f"Email {MAIL}, call or text " if EMAIL else "Call or text ") + f'<a href="tel:{TEL}">{PHONE}</a>'
UPDATED = "December 14, 2026"
PRIVACY_UPDATED = "December 14, 2026"
FREE_PRIVACY_UPDATED = "December 15, 2026"   # Rosty Free's own policy (free/privacy.html)     # maps, the daily visitor count, what stays of an account Apple bills
# The contact form's Web3Forms key ("Rosty website" in his dashboard). Web3Forms keys are public by design: they only
# let a page send to the one inbox the form is linked to.
WEB3FORMS_KEY = "44b02e0c-444c-4eee-ad5f-980b98cdd034"
YEAR = "2026"

NAV = [("live-qr.html", "Smart QR"), ("assistants.html", "Assistants"), ("automation.html", "Automation"),
       ("plans.html", "Plans"), ("demos.html", "Demos"), ("about.html", "About")]


def e(s):
    return html.escape(s, quote=True)


def icon(name, alt=""):
    return f'<img class="ico" src="assets/art/icon-{name}.svg" alt="{e(alt)}" width="56" height="56">'


def art(name, alt, w, h):
    return f'<img src="assets/art/{name}.svg" alt="{e(alt)}" width="{w}" height="{h}">'


def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{t}</li>" for t in items) + "</ul>"


def card(ic, title, text, link=None, row=False):
    more = f'<a class="more" href="{link[0]}">{link[1]} →</a>' if link else ""
    if row:
        return f'<div class="card row">{icon(ic)}<div><h3>{title}</h3><p>{text}</p>{more}</div></div>'
    return f'<div class="card">{icon(ic)}<h3>{title}</h3><p>{text}</p>{more}</div>'


def faq(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"


QR = "https://qr.rostyai.com"
# Aurora, Rosty's own assistant: the same line a business puts on its website, with Rosty's own page (liveqr-server/src/house.js).
BUBBLE = f'<script src="{QR}/embed.js" data-code="rosty" data-label="Ask Aurora" data-color="#F2600F" async></script>'


def layout(name, title, desc, body, bubble=True):
    links = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == name else ""
        links.append(f'<a href="{href}"{cur}>{label}</a>')
    nav = "".join(links)
    full = "Rosty · " + title if name != "index.html" else "Rosty · AI that works for local business"
    canon = SITE + ("" if name == "index.html" else name)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#140B24">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
<a class="brand" href="index.html"><img src="assets/rosty-mark.png" alt="" width="38" height="38"><span>Rosty<b>.</b></span></a>
<nav class="nav" aria-label="Main">{nav}<a class="btn violet small" href="contact.html">Talk to a rep</a></nav>
<details class="menu"><summary aria-label="Menu">☰</summary><nav aria-label="Main">{nav}<a href="contact.html">Talk to a rep</a></nav></details>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="cols">
<div><a class="brand" href="index.html"><img src="assets/rosty-mark.png" alt="" width="38" height="38"><span>Rosty<b>.</b></span></a>
<p>AI that works for local business, set up by someone nearby.</p><p>Live QR is our sister company.</p></div>
<div><h4>Rosty</h4><a href="live-qr.html">Smart QR</a><a href="assistants.html">Assistants</a><a href="automation.html">Automation</a><a href="plans.html">Plans</a><a href="demos.html">Demos</a><a href="chat.html">Ask Aurora</a></div>
<div><h4>Company</h4><a href="about.html">About</a><a href="contact.html">Contact</a><a href="support.html">Support</a><a href="account.html">My account</a><a href="website-chat.html">Chat on your website</a></div>
<div><h4>Legal</h4><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></div>
<div><h4>Reach us</h4>{FOOT_REACH}</div>
</div>
<div class="fine">© {YEAR} Rosty. All rights reserved.</div>
</div></footer>
{BUBBLE if bubble else ""}
</body>
</html>
"""


# ── shared pieces ──────────────────────────────────────────────────────────────────────────

PROBLEMS = [("Customers ask the same questions all day.", "Hours, menu, prices, “do you have…?”, while you’re with someone else."),
            ("Happy customers leave without a review.", "Asking feels awkward, so most never do, and the stars never come."),
            ("Follow-ups slip through the cracks.", "Quotes, callbacks, reorders: there’s no time to chase them all."),
            ("Nights go to paperwork.", "Schedules, emails, numbers and lists, after the doors close.")]

INDUSTRIES = [("cup", "Restaurants &amp; cafés", ["Answers and orders from every table code", "“86 the brisket”: every table knows at once",
                                                  "Specials email to your regulars", "Review link on every receipt"]),
              ("scissors", "Salons &amp; barbers", ["Booking code at the chair and the window", "Day-before reminders",
                                                    "Rebook nudges after five weeks", "New-client welcome email"]),
              ("wrench", "Auto &amp; tire shops", ["Quote follow-ups after two days", "Tire-season reminders to past customers",
                                                   "What fits and what’s in stock, on a counter code", "Review request after pickup"]),
              ("bag", "Retail &amp; boutiques", ["New-arrivals email", "“Do you have it in a medium?” answered",
                                                 "Birthday notes for your best customers", "Weekly sales numbers"]),
              ("spray", "Cleaning &amp; home services", ["Quotes gathered from a simple form", "Visit reminders the day before",
                                                         "Review request after every job", "Your schedule kept in step"]),
              ("dumbbell", "Gyms &amp; studios", ["Class schedule on a code at the door", "Trial-member follow-ups",
                                                  "Renewal reminders", "Questions answered after hours"])]

ROSTY_PLANS = [
    ("Assistant", "49", "An assistant that answers for you, and smart codes.", "band-a", False,
     ["A named AI assistant on your website and codes", "Live QR AI Pro included", "Orders and requests at your counter", "Agenda, calendar, email, notes and files",
      "Rosty on your Mac, iPhone and PC", "AI included: no accounts or keys", "Demos and how-tos"]),
    ("Automation", "99", "Your assistant, plus work that does itself.", "band-b", True,
     ["Everything in Assistant", "Routines and loops that run themselves", "Bots: Administrator, Sales Agent, Digital Marketer, Form Filler",
      "Morning brief on your phone", "Sales Agent, Sales Map and lead lists", "Email campaigns you approve", "Money and Sheets"]),
    ("Custom", "299", "Workflows built for your business.", "band-c", False,
     ["Everything in Automation", "Custom workflows built by your rep", "Custom bots for your business", "More AI for heavy routines",
      "Remote help on your Mac or PC", "Monthly in-person check-in"]),
]

QR_PLANS = [
    ("Codes", "99", " once", "No app, no subscription", "Printed codes in your colors, done for you.", "band-q1", False,
     ["Up to 3 custom codes", "Art codes in your colors", "Printed on 10 pieces: stickers, tents, magnets or stands",
      "Set up in person", "Fixed codes: changing one means a reprint", "Extra code design $19"]),
    ("Live", "9.99", "/mo", "+ $99 setup", "Codes you can change anytime, and see every scan.", "band-q2", True,
     ["Change where codes go anytime, no reprints", "Scans counted by code, day and hour", "Your logo, colors and art codes",
      "Change them in the Live QR app, or text your rep", "Your kit printed and placed in person", "Month to month"]),
    ("AI Pro", "24.99", "/mo", "+ $99 setup", "Live codes with AI that answers for you.", "band-q3", False,
     ["Everything in Live", "Answers customers from your menu, out loud or typed", "Orders and requests ring at your counter",
      "What’s in stock, with your prices", "1-tap review writer for every customer", "Say it, and the code changes"]),
]

FAQ_MAIN = [("Do I need to be good with computers?", "No. Your rep sets it up with you, and you talk to Rosty in plain words."),
            ("Which devices does it run on?", "Mac, iPhone and Windows PCs. Your records stay in step between them."),
            ("Does the AI cost extra?", "No. AI is included in every plan: there are no accounts or keys to set up."),
            ("Does it answer my phone?", "Not today. Rosty answers on your website and your codes, out loud or typed."),
            ("Is there a contract?", "A short, plain-language service agreement covers your setup and plan. There’s no long-term "
                                     "commitment: plans are month to month, and you can cancel anytime."),
            ("Is my information private?", "Your records live on your own devices, and the assistant only knows what you give it. "
                                           "See our <a href=\"privacy.html\">privacy policy</a>.")]


def rosty_plans():
    out = []
    for name, price, who, band, best, feats in ROSTY_PLANS:
        rib = '<div class="ribbon">MOST POPULAR</div>' if best else ""
        cls = "plan best" if best else "plan"
        out.append(f'<div class="{cls}">{rib}<div class="top-band {band}"><div class="tier">ROSTY</div><div class="name">{name}</div>'
                   f'<div class="who">{who}</div></div><div class="body"><div class="price">${price}<small>/mo</small></div>'
                   f'<div class="sub">Subscribe in the app</div>{ticks(feats)}</div></div>')
    return '<div class="plans">' + "".join(out) + "</div>"


def qr_plans():
    out = []
    for name, price, unit, setup, who, band, best, feats in QR_PLANS:
        rib = '<div class="ribbon">MOST POPULAR</div>' if best else ""
        cls = "plan qr best" if best else "plan qr"
        small = "" if unit == " once" else f"<small>{unit}</small>"
        lead = "one time" if unit == " once" else ""
        out.append(f'<div class="{cls}">{rib}<div class="top-band {band}"><div class="tier">LIVE QR</div><div class="name">{name}</div>'
                   f'<div class="who">{who}</div></div><div class="body"><div class="fine">{lead}</div><div class="price">${price}{small}</div>'
                   f'<div class="sub">{setup}</div>{ticks(feats)}</div></div>')
    return '<div class="plans">' + "".join(out) + "</div>"


def ladder():
    steps = [("s1", "band-q1", "Live QR Codes", "$99", "one time", "3 custom codes in your colors, printed on 10 pieces. Fixed codes, no app.", ""),
             ("s2", "band-q2", "Live QR Live", "$9.99", "/mo + $99 setup", "Change where codes go anytime, and count every scan.", ""),
             ("s3", "band-q3", "Live QR AI Pro", "$24.99", "/mo + $99 setup", "Answers, orders and requests from your codes, and the review writer.", ""),
             ("s4", "band-a", "Rosty", "$49", "/mo and up", "AI Pro included, plus your assistant and automation.", " rosty")]
    return '<div class="ladder">' + "".join(
        f'<div class="step {s}{extra}"><div class="sh {b}">{n}</div><div class="sb"><div class="p">{p}</div><div class="u">{u}</div><p>{d}</p></div></div>'
        for s, b, n, p, u, d, extra in steps) + "</div>"


def ready_band():
    return ('<div class="callout"><h2>Ready in one visit</h2><div class="steps">'
            '<div><b>1</b><strong>Meet your rep</strong><span>We look at your business together and pick what helps first.</span></div>'
            '<div><b>2</b><strong>Pick your plan</strong><span>Assistant, Automation or Custom, in the Rosty app.</span></div>'
            '<div><b>3</b><strong>We set you up</strong><span>Your assistant, codes and first routines, in person.</span></div>'
            '</div><a class="btn primary" href="contact.html">Talk to a rep</a></div>')


EARLY = '<p class="fine center">Some AI features roll out in early access; features may change as they do.</p>'


# ── pages ──────────────────────────────────────────────────────────────────────────────────

def home():
    probs = '<ul class="crosses">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in PROBLEMS) + "</ul>"
    inds = "".join(f'<div class="card">{icon(ic)}<h3>{n}</h3>{ticks(items)}</div>' for ic, n, items in INDUSTRIES)
    body = f"""
<section class="hero"><div class="wrap">
<div><span class="kicker">Local AI for local business</span>
<h1>Your business, <span class="glow">on autopilot.</span></h1>
<p class="lead">Rosty is one app for your Mac, iPhone and Windows PC with AI built in. It answers your customers, runs the jobs you never get to, and makes your QR codes smart, set up in person by someone nearby.</p>
<div class="actions"><a class="btn primary" href="plans.html">See plans</a><a class="btn ghost" href="#how">How it works</a></div>
<p class="note">The app is free to download. Plans from $49 a month.</p></div>
<div class="art">{art("hero", "A café counter at night: Rosty on a laptop, a customer chatting with the assistant on a phone, and a Live QR stand.", 816, 640)}</div>
</div></section>

<section class="block"><div class="wrap split">
<div><h2>Running a business is three jobs</h2>{probs}<p style="font-weight:800;color:var(--violet);font-size:19px">Rosty takes all four off your plate.</p></div>
<div>{art("missed", "A phone listing things that slipped: a missed question, an overdue quote, customers waiting, a late reorder, no reviews.", 320, 420)}</div>
</div></section>

<section class="block tint" id="how"><div class="wrap">
<div class="head"><h2>One app for your whole business</h2><p>Rosty answers your customers, keeps your calendar and lists, follows up on leads, and runs the jobs you never get to, every day.</p></div>
<div class="wide">{art("meet", "Rosty on a laptop showing the day, and a phone where the owner asks Rosty to switch a QR code to the brunch menu.", 712, 330)}</div>
<div class="grid g3" style="margin-top:28px">
<div class="card"><div class="num">1</div><h3>Talk to it like a person</h3><p>“Remind me to order napkins Friday.” “Email last month’s customers about brunch.” Typed or said out loud.</p></div>
<div class="card"><div class="num">2</div><h3>It works while you work</h3><p>Bots run your routines in the background (briefs, follow-ups, lists) and report back.</p></div>
<div class="card"><div class="num">3</div><h3>You stay in charge</h3><p>It asks you before it sends an email campaign, submits a form or does anything you’d want to see first.</p></div>
</div></div></section>

<section class="block"><div class="wrap">
<div class="head center"><h2>Three ways Rosty helps</h2></div>
<div class="grid g3">
{card("qr", "Smart Live QR codes", "Customers scan to ask, order or see what’s in stock. You change it anytime, with no reprint.", ("live-qr.html", "Smart codes"))}
{card("chat", "A named assistant", "Rosa at Corner Cafe, Max at Main Street Tire: it answers on your site and every code, any hour.", ("assistants.html", "Assistants"))}
{card("loops", "Work that does itself", "Routines and loops run your briefs, follow-ups, reminders and numbers every day.", ("automation.html", "Automation"))}
</div></div></section>

<section class="block lav"><div class="wrap">
<div class="head"><h2>Built for your business</h2><p>A few of the workflows owners ask for first. Your rep builds yours with you.</p></div>
<div class="grid g3">{inds}</div>
</div></section>

<section class="block"><div class="wrap">
<div class="head center"><h2>Start with codes. Grow into Rosty.</h2><p>Live QR is our sister company: smart QR codes for local business. Every Rosty plan includes Live QR AI Pro.</p></div>
{ladder()}
<p class="center" style="margin-top:28px"><a class="btn violet" href="plans.html">Compare plans</a></p>
</div></section>

<section class="block tint"><div class="wrap split top">
<div><h2>Questions owners ask</h2><p style="color:var(--grey)">More answers on the <a href="support.html">support page</a>.</p></div>
<div>{faq(FAQ_MAIN)}</div>
</div></section>

<section class="block"><div class="wrap">{ready_band()}</div></section>
"""
    return layout("index.html", "Home", "Rosty is AI that works for local business: a named assistant for your customers, routines that run "
                  "themselves, and smart Live QR codes, set up in person by someone nearby.", body)


def live_qr():
    jobs = [("star", "Google reviews", "Every customer gets a one-tap way to your review page."), ("cup", "Menu", "Your menu on every phone; update prices without reprinting."),
            ("check", "Guest Wi-Fi", "Customers join in one scan, no password to spell out."), ("leads", "Social pages", "Turn walk-ins into followers you can reach again."),
            ("calendar", "Bookings", "Straight to your booking page, open around the clock."), ("bag", "Order online", "Takeout and pickup orders from the table or the window, ringing at your counter."),
            ("forms", "Specials &amp; coupons", "This week’s deal today, next week’s tomorrow, same code."), ("email", "Contact card", "Save your business to their phone’s contacts in one tap.")]
    jl = "".join(card(ic, t, d, row=True) for ic, t, d in jobs)
    # the 16 templates' sample pages (liveqr-server/templates, made-up businesses; 2026-12-16). The old demo-pizza … demo-gym links still work.
    def sample(k, mark, kind, name, text):
        return (f'<div class="card"><img class="ico" src="{QR}/_/mark/{mark}.svg" alt="" width="56" height="56" style="border-radius:14px">'
                f'<h3>{kind}</h3><p><b>{name}</b>. {text}</p><a class="more" href="{QR}/demo-{k}">Open it →</a></div>')
    tries = "".join(sample(*x) for x in (
        ("restaurant", "copperlark", "Restaurant", "Copperlark Pizza", "The menu with photos, this week’s specials, a table for later, and an assistant that knows what’s gluten free."),
        ("cafe", "pennywhist", "Café &amp; sweets", "Pennywhist Creamery", "Order ahead, and today’s flavors you can filter by what you like."),
        ("gifts", "cobbleward", "Gift &amp; specialty", "Cobbleward Gifts &amp; Games", "Shop by kind and maker, where each piece was made, and manuals and cheat codes for the games."),
        ("attractions", "fernhollow", "Attractions", "Fernhollow Caverns", "Tickets and tour times, prices, what to bring, and groups and parties."),
        ("beauty", "velvetmoss", "Beauty", "Velvetmoss Studio", "Book a time, services and prices, and a walk-in check-in."),
        ("lodging", "wrenfold", "Lodging", "Wrenfold Inn", "Wi-Fi in one tap, ask the front desk, and things to do nearby."),
        ("bar", "oxbarrow", "Bars &amp; breweries", "Oxbarrow Brewing", "What’s on tap by style and ABV, the food menu, and this week’s events."),
        ("home", "thimblerock", "Home &amp; hardware", "Thimblerock Hardware", "Find it in the store by aisle, this week’s deals, and a delivery quote."),
        ("auto", "ridgeknot", "Auto &amp; tires", "Ridgeknot Tire", "Pick your car and see the tires that fit, with prices."),
        ("clothing", "gildmoor", "Clothing &amp; jewelry", "Gildmoor Jewelry &amp; Goods", "New arrivals by size and color, each piece’s story, and a fitting."),
        ("grocery", "puddlefoot", "Grocery &amp; market", "Puddlefoot Market", "This week’s deals, which aisle, and whether it’s in stock."),
        ("pro", "lanternstone", "Professional", "Lanternstone Tax &amp; Bookkeeping", "Book a consultation, the services, and a call back."),
        ("trades", "brightwick", "Home services", "Brightwick Home Services", "A free quote, call now, the service area and past work."),
        ("health", "willowvane", "Health", "Willowvane Family Medicine", "Check in at the desk, patient forms and insurance. No assistant, and no medical details asked."),
        ("storage", "boxfern", "Storage &amp; laundry", "Boxfern Storage &amp; Laundry", "Unit sizes and prices, rent online, and report a problem."),
        ("fitness", "ironwren", "Fitness", "Ironwren Fitness", "Today’s classes, workout guides, and a free day pass.")))
    body = f"""
<section class="hero light"><div class="wrap">
<div><span class="kicker">Live QR AI Pro · in every Rosty plan</span><h1>Smart codes with a brain</h1>
<p class="lead">Customers scan, then ask, order or join the Wi-Fi on one page in your colors. No app for them to download, and you change it anytime without printing again.</p>
<div class="actions"><a class="btn primary" href="#plans">Live QR plans</a><a class="btn line" href="plans.html">Rosty plans</a></div></div>
<div class="art">{art("ask-menu", "A customer asks the Corner Cafe menu what is gluten free and gets an answer.", 300, 420)}</div>
</div></section>

<section class="block"><div class="wrap split wide-art">
<div class="wide">{art("art-code", "An art QR code in violet and ember dots with the Rosty mark in the middle.", 300, 250)}</div>
<div><h2>One scan, and it answers</h2>
<div class="grid" style="gap:14px">
{card("chat", "Answers from your menu", "“What’s gluten free?” “Are you open Sunday?” Customers ask out loud or type, and get answers from your own info.", row=True)}
{card("bag", "Orders at your counter", "Orders, call backs and check-ins ring on your phone, tablet or computer. Customers pay you in person.", row=True)}
{card("wrench", "What’s in stock?", "Tires, parts, sizes: customers see what you have and the price, and ask you to hold it.", row=True)}
{card("check", "Sold out? One tap", "Change an item or a price once, and every code in the place knows.", row=True)}
</div></div></div></section>

<section class="block"><div class="wrap">
<div class="head"><h2>Try one now</h2><p>A sample page for each kind of business, all made up, all working. Open one on your phone the way your customers would.</p></div>
<div class="grid g4">{tries}</div></div></section>

<section class="block"><div class="wrap">
<div class="head"><h2>It also does this</h2></div>
<div class="grid g3">
{card("star", "1-tap review writer", "Helps a customer put their visit into words. Every customer gets your review link.", row=True)}
{card("mic", "Change it by saying so", "“Switch the door code to brunch until Sunday 3 PM,” and it’s done.", row=True)}
{card("qr", "Art codes", "Codes in your brand colors and patterns, checked to scan before they print.", row=True)}
</div></div></section>

<section class="block lav"><div class="wrap">
<div class="head"><h2>One code, every job</h2><p>Each Live QR code can open any of these, and you can switch it from one to another whenever your business needs.</p></div>
<div class="grid g2">{jl}</div></div></section>

<section class="block" id="plans"><div class="wrap">
<div class="head center"><h2>Live QR plans</h2><p>Want just the codes? Live QR is our sister company, and it works on its own.</p></div>
{qr_plans()}
<div class="grid g2" style="margin-top:28px">
<div class="card"><h3>Setup: $99, one time</h3><p>Design in your colors, printing, the kit and setup in person. Live plans are month to month, no long contract.</p></div>
<div class="card"><h3>More pieces, anytime</h3><p>Sticker $2 · table tent $5 · magnet $6 · acrylic stand $15 · extra code design $19.</p></div>
</div>
<div class="grid g2" style="margin-top:18px">
<div class="card"><h3>Manage codes yourself</h3><p>Change any code in the Live QR app or in Rosty, in seconds.</p></div>
<div class="card"><h3>Or text your rep</h3><p>No app needed: tell us what to change and we push it to your codes.</p></div>
</div>
<div style="margin-top:28px">{EARLY}</div>
</div></section>
"""
    return layout("live-qr.html", "Smart Live QR codes", "Customers scan and ask your menu, order, or see what's in stock, on a page in your colors. "
                  "Change it anytime without reprinting. Codes from $99 once or $9.99 a month.", body)


def assistants():
    body = f"""
<section class="hero light"><div class="wrap">
<div><span class="kicker">Named assistants</span><h1>Your assistant has a name</h1>
<p class="lead">Rosa at Corner Cafe. Max at Main Street Tire. Give it a name and it answers for you on your website and every Live QR code, any hour, in your voice.</p>
<div class="actions"><a class="btn primary" href="plans.html">See plans</a><a class="btn line" href="contact.html">Talk to a rep</a></div>
<p class="note">Your customers get answers. You get your time back.</p></div>
<div class="art">{art("assistant", "A café website with its assistant Rosa answering a catering question in a chat window.", 470, 420)}</div>
</div></section>

<section class="block"><div class="wrap">
<div class="grid g2">
{card("chat", "Answers from your info", "Your menu, hours, prices and policies. You approve what it knows.", row=True)}
{card("hand", "Hands off to you", "When a customer needs a person, the message comes to you in Rosty.", row=True)}
{card("brain", "Learns your answers", "Correct it once and it remembers, so the next customer gets it right.", row=True)}
{card("mic", "Ask out loud", "One tap and customers can talk to it, or type. It answers in a natural voice.", row=True)}
</div></div></section>

<section class="block lav"><div class="wrap split">
<div><h2>Set up with you, in plain words</h2><p style="color:var(--grey)">Your rep sits down with you, gathers what customers usually ask, and gives your assistant its name and voice. You see everything it knows, and you can change any of it.</p>
<p><a class="more" href="chat.html">Try ours: ask Aurora about Rosty →</a></p><p><a class="more" href="website-chat.html">How it goes on your website →</a></p></div>
<div class="card"><h3>What it is, and isn’t</h3>{ticks(["It answers on your website and your Live QR codes, by typing or out loud.", "It answers from what you gave it, and says so when it doesn’t know.",
      "It hands customers to you when they need a person.", "It doesn’t answer phone calls."])}</div>
</div></section>

<section class="block"><div class="wrap">{EARLY}{ready_band()}</div></section>
"""
    return layout("assistants.html", "Named assistants", "A named AI assistant for your business that answers customers on your website and every "
                  "Live QR code, from your own information, and hands off to you when they need a person.", body)


def automation():
    pills = ["Daily brief", "Lead follow-ups", "Review requests", "Reorder alerts", "Booking reminders", "Weekly numbers", "Email campaigns", "Form filling"]
    bots = [("bots", "Administrator", "Runs your day and checks every routine."), ("leads", "Sales Agent", "Finds leads and keeps your pipeline moving."),
            ("email", "Digital Marketer", "Writes your email campaigns for your OK."), ("forms", "Form Filler", "Fills in forms from your business info.")]
    body = f"""
<section class="hero light"><div class="wrap">
<div><span class="kicker">Routines &amp; loops</span><h1>Work that does itself</h1>
<p class="lead">A routine is a job Rosty does on a schedule. A loop strings routines together and repeats them. Bots do the work; you get the result.</p>
<div class="actions"><a class="btn primary" href="plans.html">See plans</a><a class="btn line" href="contact.html">Talk to a rep</a></div></div>
<div class="art">{art("day", "A day with Rosty: a morning brief at 7, quote follow-ups at 10, a reorder check at 1, review requests at 4 and the day's numbers at 8.", 410, 590)}</div>
</div></section>

<section class="block"><div class="wrap">
<div class="head center"><h2>How a routine starts</h2></div>
<div class="grid g3">
<div class="card"><div class="num">1</div><h3>Tell it</h3><p>Say what you want done, in plain words.</p></div>
<div class="card"><div class="num">2</div><h3>We build it</h3><p>Your rep turns it into a routine: when it runs, what it does and who to tell.</p></div>
<div class="card"><div class="num">3</div><h3>It runs</h3><p>Every day, in the background, and it reports back.</p></div>
</div>
<div class="pills" style="margin-top:30px;justify-content:center">{"".join(f'<span class="pill">{p}</span>' for p in pills)}</div>
<p class="fine center" style="margin-top:18px">Anything that sends an email campaign or submits a form asks you first.</p>
</div></section>

<section class="block lav"><div class="wrap">
<div class="head"><h2>Bots that work for you</h2><p>Each bot has one job and the tools for it. They report to you, and the Administrator checks their work.</p></div>
<div class="grid g4">{"".join(f'<div class="card">{icon(ic)}<h3>{n}</h3><p>{d}</p></div>' for ic, n, d in bots)}</div>
</div></section>

<section class="block"><div class="wrap">
<div class="head"><h2>Everything in one app</h2><p>Chat, Agenda, Calendar, Email, Notes, Files, Sheets, Money, Sales Agent, Sales Map, Leads, Live QR, Form Filler, Bots, Loops, Remote Mac, Browser and Demos, on your Mac, iPhone and Windows PC.</p></div>
<div class="wide">{art("apps", "The Rosty apps: Chat, Agenda, Calendar, Email, Notes, Files, Sheets, Money, Sales Agent, Sales Map, Leads, Live QR, Form Filler, Bots, Loops, Remote Mac, Browser and Demos.", 712, 400)}</div>
<div class="grid g2" style="margin-top:20px">
{card("remote", "Run it from your phone", "Pair your iPhone with your Mac, then check on Rosty from anywhere.", row=True)}
{card("shield", "Private by design", "Your records live on your own devices. Rosty only knows what you give it.", row=True)}
</div></div></section>

<section class="block tint"><div class="wrap">{ready_band()}</div></section>
"""
    return layout("automation.html", "Automation", "Routines and loops that run your business's daily jobs: briefs, follow-ups, review requests, "
                  "reminders and numbers, done by bots that report to you.", body)


def plans():
    body = f"""
<section class="hero light"><div class="wrap" style="grid-template-columns:1fr">
<div class="center"><span class="kicker">Plans</span><h1>Choose your plan</h1>
<p class="lead">The Rosty app is free to download. Subscribe in the app to unlock it, month to month. Every plan includes Live QR AI Pro.</p></div>
</div></section>

<section class="block"><div class="wrap">
{rosty_plans()}
<div class="grid g2" style="margin-top:30px">
<div class="card"><h3>Free to download</h3><p>Get Rosty free on your Mac, iPhone or PC, then subscribe in the app to unlock it. Month to month; cancel anytime in your store account. Store downloads are coming soon: today your rep sets you up in person.</p></div>
<div class="card"><h3>Your printed codes: $99 one time</h3><p>The QR setup: design in your colors, printing, the kit and setup in person. Extra pieces anytime.</p></div>
</div>
<div class="qrband" style="margin-top:22px"><img src="assets/art/icon-qr.svg" alt="" width="56" height="56"><div><h3 style="margin:0">Just want smart QR codes?</h3>
<p>Live QR codes start at $99 one time, or $9.99 a month for codes you can change anytime. <a href="live-qr.html#plans" style="color:#fff;font-weight:800">See Live QR plans →</a></p></div></div>
</div></section>

<section class="block lav"><div class="wrap">
<div class="head center"><h2>Why Rosty</h2></div>
<div style="overflow-x:auto"><table class="table">
<tr><th></th><th class="us">Rosty</th><th>Do-it-yourself AI tools</th><th>AI agency</th><th>Doing it all yourself</th></tr>
{"".join(f'<tr><td>{r}</td>' + "".join(('<td class="us y">✓</td>' if i == 0 else ('<td class="y">✓</td>' if v == "y" else ('<td class="n">✕</td>' if v == "n" else f'<td class="s">{v}</td>'))) for i, v in enumerate(vals)) + "</tr>"
         for r, vals in [("Set up in person by a local rep", ["y", "n", "Some", "n"]), ("Assistant, automation &amp; smart QR in one", ["y", "n", "Some", "n"]),
                         ("Answers customers from your own info", ["y", "y", "y", "n"]), ("Routines that run every day", ["y", "Some", "y", "n"]),
                         ("On your Mac, iPhone &amp; PC", ["y", "Some", "Some", "—"]), ("No tech skills needed", ["y", "n", "y", "y"]),
                         ("A person to text for changes", ["y", "n", "Some", "n"]), ("Starts under $50 a month", ["y", "Some", "n", "Your time"])])}
</table></div>
<p class="center" style="color:var(--grey);margin-top:22px;max-width:760px;margin-left:auto;margin-right:auto">A done-for-you AI assistant from an agency typically runs $300 to $900 a month, plus $1,000 or more to set up. Rosty is free to download and starts at $49 a month, set up by someone local.</p>
</div></section>

<section class="block"><div class="wrap split top">
<div><h2>Billing questions</h2></div>
<div>{faq([("How do I pay?", "Rosty plans are subscriptions inside the app, billed by the App Store or the Microsoft Store. The one-time QR setup is paid to us directly."),
           ("How do I cancel?", "In your App Store or Microsoft account’s subscriptions, anytime. Your plan runs to the end of the period you paid for."),
           ("Does AI cost extra?", "No. AI is included in every plan, sized to it. There are no accounts or keys to set up."),
           ("Can I start with Live QR and move up?", "Yes. Start with codes, and step up to Rosty whenever you’re ready: every Rosty plan includes Live QR AI Pro."),
           ("Is there a contract?", "No. Every plan is month to month.")])}</div>
</div></section>
"""
    return layout("plans.html", "Plans", "Rosty plans: Assistant $49, Automation $99 and Custom $299 a month, each with Live QR AI Pro. "
                  "Free to download; subscribe in the app. Live QR codes from $99 once.", body)


FILMS = "https://demos.rostyai.com/"
FILM_PARTS = [("Getting started", "A whole shop, set up", "From nothing to working: the page customers scan, a job that does itself, and a job in steps."),
              ("Live QR", "Codes your customers scan", "They ask, they order, they leave a review. You change it from your phone."),
              ("Every day", "Every day at the counter", "The small things that eat an hour, done in a minute."),
              ("Buttons", "Put it on a button", "One for the counter, one for the phone your customer is holding. No typing at the register."),
              ("Routines", "Jobs that do themselves", "Pick one that is ready-made, or write your own in plain words."),
              ("Loops", "Jobs in steps", "Each step uses the one before it."), ("Bots", "Helpers with a name", "One for catering, one for hiring, one for the counter."),
              ("Your website", "On your website", ""), ("Email", "Email", ""), ("Forms", "Forms", ""), ("Sales", "Finding customers", ""),
              ("Your Mac", "Your office computer", ""), ("Your iPhone", "Phone and computer together", ""), ("Security", "Kept safe", "")]
FILM_JS = """<dialog class="cinema" id="cinema" aria-label="Film"><button type="button" aria-label="Close">×</button><video controls playsinline crossorigin="anonymous"></video><p></p></dialog>
<script>(function(){var d=document.getElementById('cinema'),v=d.querySelector('video'),t=d.querySelector('p');
function shut(){v.pause();v.removeAttribute('src');v.innerHTML='';v.load();if(d.open)d.close()}
document.querySelectorAll('a.film').forEach(function(a){a.addEventListener('click',function(e){if(!d.showModal||e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();
v.poster=a.querySelector('img').src;v.innerHTML='<track kind="captions" srclang="en" label="English" src="'+a.href.replace('.mp4','.vtt')+'">';v.src=a.href;t.textContent=a.dataset.title;d.showModal();v.play().catch(function(){})})});
d.querySelector('button').addEventListener('click',shut);d.addEventListener('click',function(e){if(e.target===d)shut()});d.addEventListener('cancel',shut);v.addEventListener('ended',function(){})})()</script>"""


def films():
    """The finished films, as reel.py publish listed them (tools/demos.json): none, and the page says what is coming."""
    try:
        with open(os.path.join(HERE, "demos.json"), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return []


def demos():
    all_ = films()
    if not all_:
        mid = """<section class="block"><div class="wrap"><div class="head"><h2>Coming soon</h2><p>We’re recording these now. Your rep will show you Rosty at your counter.</p></div></div></section>"""
    else:
        known, mid = [c for c, _, _ in FILM_PARTS], ""
        for n, (cat, title, sub) in enumerate(FILM_PARTS + [(c, c, "") for c in sorted({f["category"] for f in all_}) if c not in known]):
            mine = [f for f in all_ if f["category"] == cat]
            if not mine:
                continue
            cards = "".join(f'<a class="film" href="{FILMS}{f["id"]}.mp4" data-title="{e(f["title"])}"><span class="still"><img src="{FILMS}{f["id"]}.jpg" alt="" width="1280" height="720" loading="lazy">'
                            f'<i aria-hidden="true"></i><b>{round(f["seconds"])} s</b></span><h3>{e(f["title"])}</h3><p>{e(f["summary"])}</p></a>' for f in mine)
            mid += f'<section class="block films{" tint" if n % 2 else ""}"><div class="wrap"><div class="head"><h2>{title}</h2>{f"<p>{sub}</p>" if sub else ""}</div><div class="grid g3">{cards}</div></div></section>\n'
        mid += FILM_JS
    body = f"""
<section class="hero light"><div class="wrap" style="grid-template-columns:1fr">
<div class="center"><span class="kicker">Demos</span><h1>See Rosty at work</h1>
<p class="lead">Short films of the real app with a made-up shop. Rosty answers for real; a long wait is only shown faster. They’re in the Demos app inside Rosty too.</p></div>
</div></section>
{mid}
<section class="block"><div class="wrap center"><h2>Want to see it at your counter?</h2><p class="lead">Bring your own menu, stock list or worst form.</p>
<p style="margin-top:22px"><a class="btn violet" href="contact.html">Ask for a live demo</a></p></div></section>
"""
    return layout("demos.html", "Demos", "Short films of Rosty at work: a shop set up from nothing, routines, loops, bots, Live QR codes, reviews, job posts, schedules and email.", body)


# The same steps as in the app (Live QR ▸ Website chat, LiveQRSite.builders in LiveQRWebsite.swift; tests/test_liveqr.py compares them).
BUILDERS = [
    ("WordPress", "Plugins ▸ Add New ▸ Upload Plugin ▸ choose live-qr-chat.zip (the button below) ▸ Activate. Then Settings ▸ Live QR Chat: paste the line and save. On wordpress.com, plugins need a plan that has them."),
    ("Wix", "Dashboard ▸ Settings ▸ Custom Code ▸ Add Custom Code. Paste the line, choose All pages and Body - end, then Apply. The site must be published with its own domain, which is a paid plan."),
    ("Squarespace", "Search the menu for Code Injection, paste the line into Footer and save. It needs the Core plan or higher (Business on older plans)."),
    ("Shopify", "Online Store ▸ Themes ▸ the ⋯ button ▸ Edit code ▸ layout/theme.liquid. Paste the line just above </body> and save. Only on one page: Customize ▸ Add section ▸ Custom Liquid."),
    ("Square Online", "Website ▸ Settings ▸ Tracking Tools ▸ Add new code. Give it a name, paste the line, choose End of body, save, then publish the site."),
    ("GoDaddy", "Edit site ▸ Add Section ▸ HTML. Choose In the page above, paste the line and set the box's height to 600. GoDaddy puts it in a box of its own, so the round button doesn't work there and customers type instead of talk."),
    ("Webflow", "Site settings ▸ Custom code ▸ Footer code. Paste the line, save and publish. It needs a paid site or workspace plan."),
    ("Weebly", "Settings ▸ SEO ▸ Footer Code. Paste the line, save and publish."),
    ("Google Sites", "Insert ▸ Embed ▸ Embed code. Choose In the page above, paste the line, then Next and Insert; drag the box taller. Google puts it in a box of its own, so the round button doesn't work there and customers type instead of talk."),
    ("Anything else", "Paste the line just before </body> on each page, or send it to whoever looks after the website. If the website can't take code at all, link a button to the page itself."),
]


def website_chat():
    steps = "".join(f'<details><summary>{n}</summary><p>{e(s)}</p></details>' for n, s in BUILDERS)
    line = e('<script src="https://qr.rostyai.com/embed.js" data-code="your-code" async></script>')
    body = f"""
<section class="hero light"><div class="wrap" style="grid-template-columns:1fr">
<div class="center"><span class="kicker">In every Rosty plan</span><h1>Put your assistant on your website</h1>
<p class="lead">One line of code. The same assistant that answers your Live QR codes answers on your website, in your colors, by typing or out loud.</p>
<p class="note">There’s one in the corner of this page. Go ahead, ask it something.</p></div>
</div></section>
<section class="block"><div class="wrap prose">
<h2>1. Copy your line</h2>
<p>In Rosty, open <b>Live QR</b>, your business, then <b>Website chat</b>. Pick the button’s words, color and side, look at the preview, and press <b>Copy</b>. It looks like this:</p>
<pre class="line">{line}</pre>
<h2>2. Paste it on your website</h2>
<div class="faq">{steps}</div>
<p style="margin-top:18px"><a class="btn line" href="{QR}/_/live-qr-chat.zip">The WordPress plugin</a></p>
<h2>3. Change it anytime, without touching the website</h2>
<p>New hours, a new price, something sold out: change it in Rosty and the assistant knows. The line stays the same.</p>
<h2>Good to know</h2>
{ticks(["It stands in its own frame: it can’t read your website, and your website can’t read the conversation.", "It says it’s an AI assistant, and says so when it doesn’t know something.",
        "It never asks for card numbers or passwords.", "Stuck? Your rep puts it on for you."])}
</div></section>
<section class="block lav"><div class="wrap">{ready_band()}</div></section>
"""
    return layout("website-chat.html", "Chat on your website", "Put your Rosty assistant on your website with one line of code: steps for WordPress, Wix, Squarespace, Shopify, "
                  "Square Online, GoDaddy, Webflow, Weebly and Google Sites.", body)


def chat():
    body = f"""
<section class="block"><div class="wrap">
<div class="head center"><h1>Ask Aurora</h1><p>Aurora is Rosty’s own AI assistant, and the same kind your customers would talk to. Tap <b>Talk</b> or type.</p></div>
<script src="{QR}/embed.js" data-code="rosty" data-mode="page" data-height="860" async></script>
<noscript><p class="center"><a class="btn violet" href="{QR}/rosty">Open Aurora’s page</a></p></noscript>
<p class="fine center">On a phone, <a href="{QR}/rosty">open it full screen</a>. Want to see a customer’s side? <a href="{QR}/demo-pizza">Try the sample pizza shop</a>.</p>
</div></section>
"""
    return layout("chat.html", "Ask Aurora", "Talk to Aurora, Rosty's own AI assistant: what Rosty does, what it costs and how a code that answers works.", body, bubble=False)


def about():
    body = f"""
<section class="hero"><div class="wrap" style="grid-template-columns:1fr">
<div class="center" style="max-width:820px;margin:0 auto"><span class="kicker">About Rosty</span>
<h1>Big-company tools, <span class="glow">for the business down the street.</span></h1>
<p class="lead">Our mission is to give every local business an assistant that never sleeps, work that does itself, and a real person nearby who sets it all up and keeps it working.</p></div>
</div></section>
<section class="block"><div class="wrap split">
<div><h2>Who we are</h2><p style="color:var(--grey)">Rosty is a local AI company. We set up an AI assistant, daily routines and smart QR codes for local businesses, in person, and we stay their tech support afterwards. Owners don’t need to learn anything technical: they talk to Rosty, and we handle the rest.</p>
<p style="color:var(--grey)">Live QR, our sister company, makes the smart QR codes that come with every Rosty plan.</p></div>
<div class="grid" style="gap:14px">
{card("hand", "Set up in person", "Your rep comes to you, sets everything up with you, and comes back when you need it.", row=True)}
{card("chat", "A person to text", "Want a change? Tell your rep. No tickets, no phone trees.", row=True)}
{card("shield", "Private by design", "Your records live on your devices. We keep only what we need to run the service.", row=True)}
</div></div></section>
<section class="block lav"><div class="wrap center"><h2>Locally owned in East Tennessee</h2><p style="color:var(--grey)">We’re starting close to home, one counter at a time.</p>
<p><a class="btn violet" href="contact.html">Talk to a rep</a></p></div></section>
"""
    return layout("about.html", "About", "Rosty is a local AI company: an AI assistant, daily routines and smart QR codes for local businesses, "
                  "set up in person. Locally owned in East Tennessee.", body)


FORM_TOPICS = ["A visit and a live demo", "Smart Live QR codes", "An assistant for my website or store", "Rosty Automation or Custom",
               "Help with something I have", "Something else"]
# Sends without leaving the page; with JavaScript off the form posts normally and comes back to #sent.
FORM_JS = """<script>
(function () {
  var f = document.getElementById("ask"), note = document.getElementById("ask-note"), b = f.querySelector("button");
  f.addEventListener("submit", function (ev) {
    ev.preventDefault();
    b.disabled = true; b.textContent = "Sending…"; note.textContent = "";
    var data = new FormData(f); data.delete("redirect");
    fetch(f.action, { method: "POST", headers: { Accept: "application/json" }, body: data })
      .then(function (r) { return r.json(); })
      .then(function (r) { if (!r.success) throw 0; f.reset(); location.hash = "sent"; document.getElementById("sent").focus(); })
      .catch(function () { note.textContent = "That didn’t go through. Please try again, or call or text us."; })
      .then(function () { b.disabled = false; b.textContent = "Send"; });
  });
})();
</script>"""


def contact_form():
    topics = "".join(f"<option>{e(t)}</option>" for t in FORM_TOPICS)
    return f"""
<section class="block tint" id="write"><div class="wrap ask">
<div class="head"><h2>Write to us</h2><p>Tell us about your business and we’ll get back to you.</p></div>
<div class="sent" id="sent" tabindex="-1" role="status"><h3>Thank you, we’ve got your message.</h3><p>A Rosty rep will get back to you. In a hurry? Call or text <a href="tel:{TEL}">{PHONE}</a>.</p></div>
<form class="card form" id="ask" action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">
<input type="hidden" name="subject" value="New message from rostyai.com">
<input type="hidden" name="from_name" value="Rosty website">
<input type="hidden" name="redirect" value="{SITE}contact.html#sent">
<input type="checkbox" name="botcheck" class="trap" tabindex="-1" autocomplete="off" aria-hidden="true">
<label>Your name<input name="name" autocomplete="name" maxlength="80" required></label>
<label>Business<input name="business" autocomplete="organization" maxlength="120"></label>
<label>Email<input type="email" name="email" autocomplete="email" maxlength="160" required></label>
<label>Phone <span>optional</span><input type="tel" name="phone" autocomplete="tel" maxlength="30"></label>
<label class="full">What’s it about?<select name="topic">{topics}</select></label>
<label class="full">Message<textarea name="message" rows="5" maxlength="4000" required></textarea></label>
<div class="full send"><button class="btn primary" type="submit">Send</button><p class="fine" id="ask-note" role="alert"></p></div>
<p class="fine full">Please don’t send passwords or card numbers. How we use this: <a href="privacy.html">privacy policy</a>.</p>
</form></div></section>
{FORM_JS}"""


def contact():
    body = f"""
<section class="hero light"><div class="wrap" style="grid-template-columns:1fr">
<div class="center"><span class="kicker">Contact</span><h1>Talk to a rep</h1>
<p class="lead">Rosty is set up in person. The fastest way to reach us is your local Rosty rep, who can visit your business, show you a live demo and answer your questions.</p></div>
</div></section>
<section class="block"><div class="wrap grid g3">
<div class="card"><h3>New to Rosty?</h3><p>Call or text us for a visit and a live demo, or ask for a printed Rosty Journal with our plans.</p>
<p><a class="btn violet" href="tel:{TEL}">Call {PHONE}</a></p></div>
<div class="card"><h3>Reach us</h3>{ticks(CONTACT_TICKS)}</div>
<div class="card"><h3>Already a customer?</h3><p>Text your rep, or see the <a href="support.html">support page</a> for subscriptions, codes and your data.</p></div>
</div></section>
{contact_form()}
"""
    return layout("contact.html", "Contact", "Talk to a Rosty rep: a visit to your business, a live demo and answers to your questions.", body)


def support():
    body = f"""
<section class="hero light"><div class="wrap" style="grid-template-columns:1fr">
<div class="center"><span class="kicker">Support</span><h1>We’re your tech support</h1>
<p class="lead">You shouldn’t have to figure out technology to run your business. Here’s how to get help.</p></div>
</div></section>
<section class="block"><div class="wrap grid g2">
<div class="card"><h3>Get help</h3>{ticks([HELP_LINE, "Open the Demos app in Rosty for videos and how-tos.",
     "Ask Rosty itself: “how do I set a reminder?” gets you the steps."])}</div>
<div class="card"><h3>Manage your subscription</h3>{ticks(["iPhone or iPad: Settings › your name › Subscriptions.", "Mac: App Store › your name › Account Settings › Subscriptions.",
     "Windows: your Microsoft account › Services &amp; subscriptions.",
     'Paid by card, on a free trial, or a device to sign out: <a href="account.html">your account page</a>, or Account in Rosty.'])}</div>
<div class="card"><h3>Change a Live QR code</h3><p>Change it yourself in the Live QR app or in Rosty, or text your rep and we push the change to your code. Fixed codes (the one-time plan) need a reprint to change.</p></div>
<div class="card"><h3>Your data</h3><p>Your records live on your own devices. To remove them, delete Rosty’s data on each device. To have your Live QR codes or assistant taken down, ask your rep. See our <a href="privacy.html">privacy policy</a>.</p></div>
</div></section>
<section class="block tint"><div class="wrap split top"><div><h2>Common questions</h2></div><div>{faq(FAQ_MAIN)}</div></div></section>
"""
    return layout("support.html", "Support", "Rosty support: getting help, managing your subscription, changing a Live QR code and your data.", body)


def privacy():
    body = f"""
<section class="block"><div class="wrap prose">
<h1>Privacy policy</h1><p class="stamp">Last updated {PRIVACY_UPDATED}</p>
<p>This policy explains what Rosty (“we”, “us”) collects when you use the Rosty apps for Mac, iPhone and Windows, the Live QR codes that come with Rosty plans, and this website, and what we do with it. In short: your business records stay on your devices, we use what we receive only to run the service, and we never sell it.</p>
<p>Using <b>Rosty Free</b>, our free app for everyone? It has <a href="free/privacy.html">its own policy</a>: it sends us nothing.</p>

<h2>Your records stay on your devices</h2>
<p>What you keep in Rosty (your agenda, notes, files, sheets, money records, leads, sales and settings) is stored on your own devices. When you pair your devices, Rosty keeps them in step with each other; that connection is encrypted from one device to the other, and when it passes through our relay, the relay carries it without being able to read it.</p>

<h2>AI requests</h2>
<p>When you or your assistant use AI, the text needed to answer that request is sent through our service to the AI model providers we work with, and the answer comes back to you. We pass these requests through without keeping their content, we don’t use them for advertising, and we choose providers whose terms let us keep your business information out of their model training wherever we can.</p>

<h2>Your assistant’s conversations</h2>
<p>When customers ask your assistant something, on your website, your codes or ours, by typing or out loud, their words are used to answer them and then they’re gone: we don’t keep the questions, the answers or any recording. We count how many answers were given each day, not who asked or what.</p>
<p>If a customer taps Talk, their phone asks them first. Their microphone is used only while the page shows that it’s listening, it turns itself off after 30 quiet seconds, and what they say is sent as a short sound clip, turned into words and thrown away.</p>
<p>The companies that do this work for us are <b>Groq</b> (understanding speech and writing answers, with its zero data retention setting on) and <b>Cloudflare</b> (our servers, the voice that answers, and AI when Groq is busy). Neither may train its models on it.</p>

<h2>Orders, messages and requests</h2>
<p>When a customer sends an order, a message, a check-in or a “hold these for me” from a business’s page, what they typed (a name, and a phone number if they give one) is kept on our server so the business’s Front Desk can show it. It’s deleted as soon as the business finishes or declines it, and after 7 days at most. The business’s own devices keep finished requests for 90 days. We don’t read them or use them for anything else.</p>
<p>Nothing is paid on our pages: the customer pays the business, at the counter or on the business’s own checkout. Our pages never ask for a card number.</p>
<p>Some shops let Rosty fill in their own order page. Then a browser on our service opens that page and types the order, with the name and phone number the customer gave, while the customer watches. That shop receives the order as if the customer had typed it. The browser is closed afterwards and keeps nothing.</p>

<h2>Your Rosty account</h2>
<p>If you sign in to Rosty, our service keeps your email address, your business’s name, your plan (which one, until when, and whether Apple, a card, a trial key or your rep pays for it) and the list of devices that are signed in: what kind each is and when it was last seen. We use your address to send you the six numbers you sign in with and, if you’re on a free trial, a note before it ends. We don’t send advertising to it. There is no password. If you sign a device out, we keep its random number so it stays out, until it signs in again or you delete the account. We also count how many sign-in emails one internet connection asks for, under a scrambled number that we delete the next day.</p>
<p>On our website, your browser keeps you signed in only until you close the tab. It also keeps one random number, so this browser shows as one device in your list and not a new one each time.</p>
<p>You can delete the account yourself, in Rosty (Account) or on <a href="account.html">your account page</a>. That deletes all of the above from our service and signs every device out. If Apple bills your plan, we keep a scrambled number for that subscription, its plan and last day, and how much AI it used this month, until the paid month and the calendar month are over. It has no name, address or device. Your records stay on your own devices.</p>

<h2>Your devices and apps from your rep</h2>
<p>When your Rosty is connected to our service, each device tells it a random number made for that device, what kind of device it is and its system version, the version of Rosty and of your setup, and when it last checked in. If your rep sent you a small app, such as Staff training, it also says that the device has it and the day it was last opened. It never says what you wrote in it: that stays on your devices. Delete an app in Rosty and it goes from your devices and our server, with everything in it; we keep only its id, the day, and whether you or your rep deleted it, so it can’t come back.</p>

<h2>Maps</h2>
<p>Sales Map in Rosty shows your leads on a map from <b>Google Maps</b> or <b>Apple Maps</b>; you choose which in its settings. The addresses you put on it, and the shops you tap, go from your device straight to that company to be found. We only count how many maps and look-ups your business uses in a month. Google handles what it gets under its own <a href="https://policies.google.com/privacy">privacy policy</a>.</p>

<h2>Live QR codes</h2>
<p>When someone scans a live code, our server sends them to the page you chose and counts the scan by code, day and hour, and whether it came from an iPhone, an Android phone or something else. We don’t identify the person scanning. You see these counts in Rosty, and we see them too, with how much of your plan your business uses, so we can look after your account; we never sell them or use them for advertising. Like any website, our servers see an internet address while handling the request; we don’t keep it. So that one visitor can’t use up a shop’s assistant or fill its counter, we count by a scrambled form of that address, which is deleted when the day is over.</p>

<h2>Payments</h2>
<p>Rosty subscriptions are bought and managed through the App Store or the Microsoft Store, or by card on our website, where the payment page belongs to <b>Stripe</b>. They handle your payment details; we never see your card number. A free trial key needs no card. If you pay us directly for a QR setup, the payment is handled by our payment provider, not stored by us.</p>

<h2>Bank connections</h2>
<p>If you connect a bank in Rosty’s Money app, the connection runs through the provider you connect with, and its access keys are kept in your device’s secure keychain. We never see your bank password.</p>

<h2>This website</h2>
<p>This site sets no cookies and uses no analytics and no advertising trackers. Its pages are served by GitHub or Cloudflare, whose servers handle each request.</p>
<p>The round button in the corner opens Aurora, our own AI assistant, in a frame of its own. Nothing is sent until you type or talk to it, and then it works as described above.</p>
<p>If you write to us on the <a href="contact.html">contact page</a>, what you type (your name, email, message and anything else you fill in) is delivered to our inbox by Web3Forms, a form service, and we use it to answer you.</p>

<h2>Sharing</h2>
<p>We don’t sell your information. We share it only with the services that run Rosty (AI model providers, hosting, our contact form’s delivery, the stores and payment providers) to do the job you asked for, or when the law requires it.</p>

<h2>Children</h2>
<p>Rosty is a tool for businesses and isn’t meant for children under 13.</p>

<h2>Your choices</h2>
<ul><li>Delete Rosty’s data on a device to remove your records from it.</li><li>Cancel your subscription anytime: in your store account, or on your account page if you pay by card.</li><li>Delete your Rosty account, in Rosty or on your account page.</li><li>Ask your rep to take down your Live QR codes or your assistant.</li></ul>

<h2>Changes and contact</h2>
<p>If we change this policy, we’ll update the date above. Questions about privacy? {ASK_LINE}, or ask your Rosty rep.</p>
</div></section>
"""
    return layout("privacy.html", "Privacy policy", "How Rosty handles your information: records on your devices, AI requests passed through, "
                  "Live QR scan counts, and no selling of data.", body)


def free_privacy():
    """Rosty Free's own policy (the App Store listing links it): the free app for everyone, which sends Rosty LLC nothing."""
    body = f"""
<section class="block"><div class="wrap prose">
<h1>Rosty Free privacy policy</h1><p class="stamp">Last updated {FREE_PRIVACY_UPDATED}</p>
<p>This policy is for <b>Rosty Free</b>, the free assistant for Mac and iPhone from Rosty (“we”, “us”). In short: we collect nothing from Rosty Free. It has no account, nothing to buy, no ads and no tracking, and what you keep in it stays on your devices. (Our business app, Rosty AI, has <a href="privacy.html">its own policy</a>.)</p>

<h2>Nothing comes to us</h2>
<p>Rosty Free has no Rosty account and no server of ours that your information passes through. We don’t receive your chats, lists, notes, files, sheets, money records, settings or AI keys. There is no analytics, advertising or tracking code in the app.</p>

<h2>What stays on your devices</h2>
<p>Your agenda, notes, memory, files, sheets, money records, bots, routines and settings are kept in Rosty Free’s own folder on each device. AI keys you add are sealed with your device’s keychain. When you pair your own devices, they keep each other up to date directly. Delete the app (on a Mac, also its folder, Library ▸ RostyFree) and it’s all gone.</p>

<h2>The AI you choose</h2>
<ul>
<li><b>A model you download</b> runs on your device, and what you ask stays on it. The model file comes from Hugging Face, which sees the download like any website visit.</li>
<li><b>A key of your own</b> from an AI company (such as Google, Groq or OpenRouter): what you ask, and the parts of your notes, files, email or pictures the job needs, go from your device straight to that company, under your account with it and its own terms and privacy policy. Rosty Free asks you first, and you can take that back in Settings ▸ AI in use.</li>
</ul>
<p>AI makes mistakes. Check what matters before you act on it.</p>

<h2>Services you use through it</h2>
<p>When you ask, Rosty Free works with services under your own accounts, straight from your device: your email and calendar, a web search, a page or form you ask it to open, the weather for a place you name, and in Money, a file from your bank or a read-only connection you set up with your own key (such as Plaid, Stripe or Square). Each of them sees what it needs for that request and handles it under its own privacy policy. Money never moves money. Form Filler never types a password or card number, and the last Send button waits for you.</p>

<h2>Your devices together</h2>
<p>Remote Mac and Platform Connect link your own devices, encrypted from one to the other. On the same Wi-Fi they connect directly. From anywhere else they go through a relay you set up on your own Cloudflare account, which carries the connection without being able to read it. We run no relay for Rosty Free.</p>

<h2>Permissions</h2>
<p>Rosty Free asks before it uses your microphone, camera, photos, calendar, contacts or screen, and only for the thing you are doing: voice mode, a scan, a picture you share, your agenda, Remote Mac or Computer Use. What it hears or sees is used on your device, or by the AI company you chose when the job needs AI.</p>

<h2>How-to films</h2>
<p>Demos plays its films from demos.rostyai.com, our film server on Cloudflare. Like any website it sees an internet address while it sends a film; we keep no record of who watches.</p>

<h2>Apple and the App Store</h2>
<p>Apple handles downloads and updates. If you chose to share analytics with app developers in your device’s settings, Apple may send us crash reports and usage numbers that don’t identify you.</p>

<h2>Children</h2>
<p>Rosty Free is meant for people 18 and older.</p>

<h2>Changes and contact</h2>
<p>If we change this policy, we’ll update the date above. Questions? {ASK_LINE}.</p>
</div></section>
"""
    # below the root: a base keeps its relative links working, as on the 404 page
    return layout("free/privacy.html", "Rosty Free privacy policy", "Rosty Free collects nothing: no account, no ads, no tracking. "
                  "Your data stays on your devices, and AI is yours to choose.", body).replace("<head>\n", "<head>\n<base href=\"/\">\n", 1)


def terms():
    body = f"""
<section class="block"><div class="wrap prose">
<h1>Terms of use</h1><p class="stamp">Last updated {UPDATED}</p>
<p>These terms cover the Rosty apps, the Live QR codes that come with Rosty, and this website. By using them you agree to these terms.</p>

<h2>Subscriptions</h2>
<p>The Rosty app is free to download; a subscription unlocks it on all your business’s devices. Subscriptions renew automatically each month until you cancel: in your App Store or Microsoft account if you bought it there, or on <a href="account.html">your account page</a> if you pay us by card. A store handles billing, renewals and refunds under its own terms. Prices are shown before you subscribe.</p>
<p>A free trial key from your Rosty rep opens Rosty for one business, for the time written on it, starting the day it’s first used. It needs no card and never turns into a paid plan by itself. When it ends, Rosty locks, nothing is deleted, and you can still export your records.</p>

<h2>QR setup and printed pieces</h2>
<p>The one-time QR setup covers design, printing, the kit and setting it up in person, as agreed with your rep. Fixed codes always open the same thing; changing one means a reprint. Live codes can be changed while your Live QR or Rosty plan is active.</p>

<h2>Using Rosty well</h2>
<ul><li>Use Rosty only for lawful business purposes.</li><li>Don’t use it to send spam, to mislead people or to pretend to be someone else.</li>
<li>You’re responsible for the information you give your assistant and for what you publish with Rosty. Review what your assistant knows, and keep it current.</li></ul>

<h2>AI answers</h2>
<p>The assistants on Live QR codes and websites are AI, not people, and they say so. AI can make mistakes. Your assistant answers from the information you gave it, but check anything important, and tell your rep when an answer needs fixing.</p>

<h2>Maps</h2>
<p>Sales Map can show Google’s map. When it does, you are also using Google Maps, under the <a href="https://maps.google.com/help/terms_maps/">Google Maps/Google Earth Additional Terms of Service</a> and <a href="https://policies.google.com/privacy">Google’s privacy policy</a>. Each plan includes a fair monthly share of it; after that the same screen shows Apple’s map.</p>

<h2>Your content</h2>
<p>What you put into Rosty stays yours. You let us process it only to provide the service to you.</p>

<h2>Availability</h2>
<p>We work to keep Rosty running, but it may sometimes be unavailable, and features, especially those in early access, may change. We may suspend accounts that break these terms.</p>

<h2>Limits</h2>
<p>Rosty is provided “as is”. To the extent the law allows, we aren’t liable for indirect or lost-profit damages, and our total liability is limited to what you paid us in the three months before the claim.</p>

<h2>Changes and law</h2>
<p>We may update these terms and will change the date above when we do. These terms are governed by the laws of the State of Tennessee. Questions? {ASK_LINE}.</p>
</div></section>
"""
    return layout("terms.html", "Terms of use", "The terms for using Rosty: subscriptions, QR setup, using Rosty well, AI answers and your content.", body)


def apps():
    body = """
<section class="hero light"><div class="wrap" style="grid-template-columns:1fr">
<div class="center"><span class="kicker">Apps</span><h1>Small apps your rep can send</h1>
<p class="lead">Made for your business, opened inside Rosty. You press Add, and you can delete one anytime, with everything in it.</p></div>
</div></section>
<section class="block"><div class="wrap"><div class="grid g2">
<div class="card"><h3>Staff training</h3><p>Your menu, prices, allergies, food safety and “how we do it here”, as study cards and practice tests. New people learn them on a phone or tablet before their first shift.</p><p><a class="btn violet" href="apps/training/">Try it with a made-up diner</a></p></div>
<div class="card"><h3>How they work</h3><p>Each one runs by itself, with no internet and no access to your phone or your other records. What your team writes in it stays on your own devices.</p><p>For Mac, iPhone and iPad, with any Rosty plan.</p></div>
</div></div></section>
"""
    return layout("apps.html", "Apps", "Every small app a Rosty rep can send a business, with a copy of each to try.", body)


# Where a business gets the apps. Until they are in the stores a rep puts them on its devices.
GET_ROSTY = "Your Rosty rep puts Rosty on your iPhone, iPad or Mac with you."


def account_page(which, title, desc, head, lead):
    body = f"""
<section class="hero light slim"><div class="wrap" style="grid-template-columns:1fr">
<div class="center"><span class="kicker">{head}</span><h1>{title}</h1><p class="lead">{lead}</p></div>
</div></section>
<section class="block near"><div class="wrap account" id="account" data-page="{which}" data-get="{e(GET_ROSTY)}">
<noscript><div class="card"><p>This page needs JavaScript. Switch it on in your browser, or {ASK_LINE[0].lower() + ASK_LINE[1:]} and we’ll do it with you.</p></div></noscript>
</div></section>
<script src="assets/account.js"></script>
"""
    return layout(which + ".html", title, desc, body, bubble=False)          # it would sit on the form's button on a phone


def start():
    return account_page("start", "Start with your key", "Open Rosty with the free trial key from your Rosty rep: no card, nothing to cancel.", "Free trial",
                        "The key from your Rosty rep opens Rosty for your business. No card, and nothing to cancel.")


def account():
    return account_page("account", "Your account", "Your Rosty plan, the devices that are signed in, and your receipts.", "Account",
                        "Your plan, your devices and your receipts.")


def not_found():
    body = """<section class="block"><div class="wrap center"><h1>Page not found</h1><p style="color:var(--grey)">That page isn’t here.</p>
<p><a class="btn violet" href="index.html">Go home</a></p></div></section>"""
    # served for any missing path: a base keeps its relative links working below the root
    return layout("404.html", "Not found", "This page isn't here.", body).replace("<head>\n", "<head>\n<base href=\"/\">\n", 1)


PAGES = {"index.html": home, "live-qr.html": live_qr, "assistants.html": assistants, "automation.html": automation,
         "plans.html": plans, "demos.html": demos, "about.html": about, "chat.html": chat, "website-chat.html": website_chat, "contact.html": contact, "support.html": support, "apps.html": apps,
         "start.html": start, "account.html": account,
         "privacy.html": privacy, "free/privacy.html": free_privacy, "terms.html": terms, "404.html": not_found}


if __name__ == "__main__":
    for name, fn in PAGES.items():
        os.makedirs(os.path.dirname(os.path.join(ROOT, name)), exist_ok=True)
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(fn())
    # the apps a rep sends, to try (App Review 4.7.4 wants a link to each): the same files Rosty sends, with the sample content in them
    sent = os.path.join(os.environ.get("ROSTY_MAC_REPO", os.path.expanduser("~/Developer/Rostyslav")), "sent-apps")
    if os.path.isdir(sent):
        for a in sorted(os.listdir(sent)):
            if os.path.isfile(os.path.join(sent, a, "index.html")):
                shutil.rmtree(os.path.join(ROOT, "apps", a), ignore_errors=True)
                shutil.copytree(os.path.join(sent, a), os.path.join(ROOT, "apps", a), ignore=shutil.ignore_patterns(".*"))
    urls = "".join(f"<url><loc>{SITE}{'' if n == 'index.html' else n}</loc></url>" for n in PAGES if n not in ("404.html", "account.html"))
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\nSitemap: " + SITE + "sitemap.xml\n")
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    with open(os.path.join(ROOT, "CNAME"), "w", encoding="utf-8") as f:     # GitHub Pages' custom domain
        f.write(DOMAIN)
    print("built", len(PAGES), "pages")
