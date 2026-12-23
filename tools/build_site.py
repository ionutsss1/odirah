#!/usr/bin/env python3
"""Build the ODIRAH concept site into site/.

Every page shares one header, menu, footer and bag, written here once.
Run from the repository root:  python3 tools/build_site.py
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
SRC = ROOT / "tools" / "src"

import hashlib


def asset_version():
    """Short content hash of the shared CSS and JS, so browsers fetch fresh copies after every change."""
    h = hashlib.sha1()
    for f in ("assets/css/odirah.css", "assets/js/odirah.js"):
        h.update((SITE / f).read_bytes())
    return h.hexdigest()[:10]


WORDMARK = re.search(r' d="([^"]+)"', (SITE / "assets/brand/odirah-wordmark.svg").read_text()).group(1)
VB = "0 0 1104.91 221.00"
ARROW = '<svg aria-hidden="true"><use href="#arrow"/></svg>'

ARCH = [
    dict(id="silk-and-ashes", n="I", arch="The Maiden", name="Silk & Ashes", tone="#EDE5E1",
         story="Silver morning light on silk. The self before the world arrived.",
         text="Before the world asks anything of her, there is a quiet room, silver light and the soft weight of silk. Silk & Ashes holds the first breath of the day: the self that exists before any role begins, unhurried and entirely her own.",
         world="An oval mirror, ivory silk, white lilies and a strand of pearls, in the pale light of early morning.",
         paint="A white swan on a still lake at first light, the sun laying a pale path across the water.",
         draw="A swan on a still lake, low hills and the sun above its path of light."),
    dict(id="skin-and-shadow", n="II", arch="The Lover", name="Skin & Shadow", tone="#E8DCD2",
         story="Warm skin, a shadow on the wall, the hour no one else sees.",
         text="The hour when the door is closed and the light is low. Skin & Shadow is warmth carried close to the body: the intimacy that needs no audience, the part of you that only one person knows.",
         world="Bronze satin, the shadow of leaves on a warm wall, and the low glow of late evening.",
         paint="Bronze satin and dried blossom in low light, the shadow of a leafed branch on a warm wall."),
    dict(id="ember-and-desire", n="III", arch="The Seductress", name="Ember & Desire", tone="#EBD9D3",
         story="Velvet, ember and a mirror that keeps your secret.",
         text="A curtain drawn, a glow that does not go out. Ember & Desire is the part of you that knows its own pull and does not apologise for it: certain, warm and impossible to overlook.",
         world="Red velvet, a gilded mirror, a ruby decanter and an iris, lit by the colour of embers.",
         paint="Red velvet in a gilded mirror, a ruby decanter and a dark red iris in a glass vase."),
    dict(id="stars-and-whisper", n="IV", arch="The Wanderer", name="Stars & Whisper", tone="#E4E0E2",
         story="A tent of light under the open sky. Home is where you breathe.",
         text="A night in the open, a lantern, a horizon that keeps moving. Stars & Whisper is for the self that feels most at home while travelling, carrying a small light through very large spaces.",
         world="A desert under the Milky Way, a crescent moon and a single tent glowing with lantern light.",
         paint="A lantern-lit tent and a camel among golden dunes, under the Milky Way and a crescent moon."),
    dict(id="velvet-and-poise", n="V", arch="The Queen", name="Velvet & Poise", tone="#E9E0DD",
         story="Stillness, gold, and a key she has always held.",
         text="Stillness as a form of power. Velvet & Poise carries the composure of someone who has always held the key and never needed to show it: unhurried, generous and entirely sure of her ground.",
         world="A palace balcony over the river, purple velvet, a sealed scroll, a golden key and a white lily.",
         paint="A palace terrace over the river, a purple velvet curtain, a sealed scroll and a white lily."),
    dict(id="rain-and-solace", n="VI", arch="The Healer", name="Rain & Solace", tone="#E5E4DA",
         story="Rain on old stone. The quiet that puts you back together.",
         text="Rain over old stone and a garden slowly taking back its ruins. Rain & Solace is the quiet that gathers you up and puts you back together, the part of you that tends to others and, at last, to herself.",
         world="An overgrown archway after rain, moss, white wildflowers and clear water over old steps.",
         paint="A stream running through ivy-covered arches, an old piano, and a bowl of herbs on white linen."),
]

NAV = [("collection.html", "Fragrances"), ("discovery-kit.html", "Discovery Kit"),
       ("the-house.html", "The House"), ("the-house.html#manifesto", "Manifesto"), ("shop.html", "Shop")]


def e(s):
    return html.escape(s, quote=True)


def img(base, name, alt, sizes, small=640, large=1200, w=1200, h=1490, lazy=True):
    return (f'<img src="{base}assets/img/{name}-{small}.webp" srcset="{base}assets/img/{name}-{small}.webp {small}w, '
            f'{base}assets/img/{name}-{large}.webp {large}w" sizes="{sizes}" width="{w}" height="{h}"'
            f'{" loading=\"lazy\"" if lazy else ""} decoding="async" alt="{e(alt)}">')


def page(path, title, description, body, current=None, has_hero=False, extra_end=""):
    VERSION = asset_version()
    depth = path.count("/")
    base = "../" * depth
    doc = f"""<!doctype html>
<html lang="en" data-base="{base}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<meta name="theme-color" content="#301E15">
<link rel="icon" href="{base}assets/brand/odirah-wordmark.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Jost:wght@400;500&family=Cormorant+SC:wght@500;600&display=swap">
<link rel="stylesheet" href="{base}assets/css/odirah.css?v={VERSION}">
<script src="{base}assets/js/vendor/gsap.min.js" defer></script>
<script src="{base}assets/js/vendor/ScrollTrigger.min.js" defer></script>
<script src="{base}assets/js/vendor/ScrollToPlugin.min.js" defer></script>
<script src="{base}assets/js/odirah.js?v={VERSION}" defer></script>
</head>
<body{' class="has-hero"' if has_hero else ''}>
<a class="skip" href="#main">Skip to content</a>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="wordmark" viewBox="{VB}"><path fill="currentColor" d="{WORDMARK}"/></symbol>
  <symbol id="arrow" viewBox="0 0 14 10"><path d="M0 5h12.5M8.5 1l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.2"/></symbol>
  <symbol id="i-menu" viewBox="0 0 22 12"><path d="M0 1.5h22M0 10.5h22" fill="none" stroke="currentColor" stroke-width="1.2"/></symbol>
  <symbol id="i-search" viewBox="0 0 22 22"><circle cx="9.5" cy="9.5" r="7" fill="none" stroke="currentColor" stroke-width="1.2"/><path d="M14.6 14.6L21 21" fill="none" stroke="currentColor" stroke-width="1.2"/></symbol>
  <symbol id="i-bag" viewBox="0 0 20 22"><path d="M2.5 7h15l-1.2 14H3.7z M6.5 7V5.5a3.5 3.5 0 0 1 7 0V7" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round"/></symbol>
</svg>

<header class="site-header" id="top">
  <div class="nav">
    <div class="nav-start">
      <button class="menu-btn" type="button" aria-controls="menu" aria-expanded="false" data-open-menu><svg class="ico" aria-hidden="true"><use href="#i-menu"/></svg><span>Menu</span></button>
    </div>
    <a class="logo" href="{base}index.html" aria-label="ODIRAH, home"><svg viewBox="{VB}" aria-hidden="true"><use href="#wordmark"/></svg></a>
    <div class="nav-end">
      <a class="ico-btn" href="{base}shop.html" aria-label="Search"><svg class="ico" aria-hidden="true"><use href="#i-search"/></svg></a>
      <button type="button" class="ico-btn" data-open-bag aria-controls="bag" aria-label="Bag"><svg class="ico" aria-hidden="true"><use href="#i-bag"/></svg><span class="count" data-count>0</span></button>
    </div>
  </div>
</header>

<div class="menu" id="menu" aria-label="Menu" role="dialog" aria-modal="true">
  <div class="menu-top">
    <button type="button" class="label" data-close-menu>Close</button>
    <a class="logo" href="{base}index.html" aria-label="ODIRAH, home" style="width:108px" data-close-menu><svg viewBox="{VB}" aria-hidden="true"><use href="#wordmark"/></svg></a>
    <button type="button" class="ico-btn" data-open-bag aria-label="Bag"><svg class="ico" aria-hidden="true"><use href="#i-bag"/></svg><span class="count" data-count>0</span></button>
  </div>
  <nav class="menu-nav" aria-label="Main">
    <details open><summary>Collections</summary><div><a href="{base}collection.html" data-close-menu>The Archetypes: HER</a></div></details>
    <details><summary>Shop</summary><div><a href="{base}shop.html" data-close-menu>All products</a><a href="{base}shop.html?filter=fragrance" data-close-menu>Fragrances</a><a href="{base}discovery-kit.html" data-close-menu>Discovery Kit</a></div></details>
    <details><summary>The House</summary><div><a href="{base}the-house.html#philosophy" data-close-menu>Our philosophy</a><a href="{base}the-house.html#art-of-perfumery" data-close-menu>The art of perfumery</a><a href="{base}the-house.html#commitment" data-close-menu>Our commitment</a></div></details>
  </nav>
  <div class="utility label"><a href="{base}shop.html">Search</a><a href="#account" data-soon="Accounts arrive with the Shopify build.">Account</a><a href="{base}contact.html">Contact</a></div>
</div>

<main id="main">
{body.replace("{B}", base)}
</main>

<footer class="mosaic footer" id="contact">
  <div class="panel foot-news">
    <span class="logo"><svg viewBox="{VB}" role="img" aria-label="ODIRAH"><use href="#wordmark"/></svg></span>
    <p>Letters from the house. New worlds, first.</p>
    <form data-news novalidate>
      <label for="news-email" class="sr">Email address</label>
      <input id="news-email" name="email" type="email" placeholder="Email address" autocomplete="email" required>
      <button type="submit">Join</button>
    </form>
    <p class="msg" aria-live="polite" data-news-msg></p>
  </div>
  <div class="panel links"><h3>Shop</h3><ul><li><a href="{base}shop.html">All products</a></li><li><a href="{base}shop.html?filter=fragrance">Fragrances</a></li><li><a href="{base}discovery-kit.html">Discovery Kit</a></li><li><a href="{base}collection.html">The Archetypes: HER</a></li></ul></div>
  <div class="panel links"><h3>The House</h3><ul><li><a href="{base}the-house.html#philosophy">Our philosophy</a></li><li><a href="{base}the-house.html#art-of-perfumery">The art of perfumery</a></li><li><a href="{base}the-house.html#commitment">Our commitment</a></li><li><a href="{base}the-house.html#manifesto">Manifesto</a></li></ul></div>
  <div class="panel links"><h3>Help</h3><ul><li><a href="{base}contact.html#help">Shipping &amp; returns</a></li><li><a href="{base}contact.html#help">FAQ</a></li><li><a href="{base}contact.html#legal">Legal</a></li><li><a href="{base}contact.html">Contact</a></li></ul></div>
  <div class="panel foot-base"><span>© 2026 ODIRAH. All rights reserved.</span><span>Concept preview. Prices, vial size and fragrance copy to be confirmed.</span></div>
</footer>

<div class="scrim" data-scrim></div>
<aside class="bag" id="bag" role="dialog" aria-modal="true" aria-labelledby="bag-title">
  <header><h2 id="bag-title">Your bag</h2><button type="button" class="label" data-close-bag>Close</button></header>
  <div class="items" data-items></div>
  <footer>
    <div class="row"><span class="label">Subtotal</span><span>Price on launch</span></div>
    <p class="note">Shipping and taxes are calculated at checkout.</p>
    <button type="button" class="btn btn--dark" data-checkout>Checkout</button>
    <p class="note" data-checkout-msg aria-live="polite"></p>
  </footer>
</aside>
<div class="offer" id="offer" role="dialog" aria-modal="true" aria-labelledby="offer-title" data-offer-box>
  <div class="offer-card">
    <figure class="offer-img"><img src="{base}assets/img/copper-veil-1000.webp" width="1000" height="500" loading="lazy" decoding="async" alt=""></figure>
    <div class="offer-body">
      <button type="button" class="offer-x" data-offer-close aria-label="Close">&times;</button>
      <h2 id="offer-title">10% off your first order</h2>
      <p>Join the letters from the house and receive 10% off your first ODIRAH order.</p>
      <form data-offer novalidate>
        <label for="offer-email" class="sr">Email address</label>
        <input id="offer-email" name="email" type="email" placeholder="Email address" autocomplete="email" required>
        <button type="submit" class="btn btn--dark">Claim 10%</button>
      </form>
      <p class="msg" aria-live="polite" data-offer-msg></p>
      <button type="button" class="offer-skip" data-offer-close>No, thank you</button>
    </div>
  </div>
</div>
{extra_end}
</body>
</html>
"""
    out = SITE / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    return out


def wide(base, name, alt, lazy=True):
    lazy_attr = ' loading="lazy"' if lazy else ''
    return (f'<img src="{base}assets/img/{name}-1200.webp" srcset="{base}assets/img/{name}-1200.webp 1200w, {base}assets/img/{name}-2000.webp 2000w" '
            f'sizes="(max-width:860px) 100vw, 66vw" width="2000" height="1333"{lazy_attr} decoding="async" alt="{e(alt)}">')


KIT_SPLIT = """
  <section class="mosaic split rev" aria-labelledby="kit-title">
    <div class="panel text-panel kit-panel">
      <div class="reveal">
        <h2 id="kit-title">Meet all six before you choose.</h2>
        <p class="lede">Wear one archetype a day, on skin, not paper. Notice which one stays with you into the evening. That is usually her.</p>
      </div>
      <div class="panel-foot reveal">
        <ul class="spec">
          <li><span>Inside</span><span>All six fragrances</span></li>
          <li><span>Vials</span><span>6 × 7 or 10 ml</span></li>
          <li><span>Box</span><span>Dedicated Discovery Kit box</span></li>
        </ul>
        <div style="display:flex;flex-wrap:wrap;gap:10px">
          <button type="button" class="btn btn--light" data-add="kit">Add the kit to bag""" + ARROW + """</button>
          <a class="btn" style="color:var(--blush)" href="{B}discovery-kit.html">View the kit</a>
        </div>
      </div>
    </div>
    <figure class="panel media wide" style="margin:0">{KIT_IMG}</figure>
  </section>"""


def shop_cards(eager=0, exclude=None):
    """The fragrance cards, shared by the shop, the homepage and the product pages."""
    return "".join(f"""<article class="panel shop-card" data-type="fragrance">
      <a class="shop-img" href="{{B}}fragrances/{a['id']}.html" tabindex="-1" aria-hidden="true">{img("{B}", "product-" + a["id"], "", "(max-width:860px) 50vw, 33vw", lazy=k >= eager)}</a>
      <div class="shop-body">
        <h2><span class="h-coll">The Archetypes: HER</span><a href="{{B}}fragrances/{a['id']}.html">{e(a['name'])}</a></h2>
        <p class="shop-arch">{a['arch']}</p>
        <p class="shop-meta"><span>100 ml</span><span>Price on launch</span></p>
        <button type="button" class="btn btn--dark" data-add="{a['id']}" aria-label="Add {e(a['name'])} to bag">Add to bag</button>
      </div>
    </article>""" for k, a in enumerate(ARCH) if a["id"] != exclude)


KIT_CARD = f"""<article class="panel shop-card" data-type="kit">
      <a class="shop-img" href="{{B}}discovery-kit.html" tabindex="-1" aria-hidden="true">{wide("{B}", "kit-hand", "").replace("(max-width:860px) 100vw, 66vw", "(max-width:860px) 100vw, 60vw")}</a>
      <div class="shop-body">
        <h2><span class="h-coll">The Archetypes: HER</span><a href="{{B}}discovery-kit.html">Discovery Kit</a></h2>
        <p class="shop-arch">All six archetypes</p>
        <p class="shop-meta"><span>6 × 7 or 10 ml</span><span>Price on launch</span></p>
        <button type="button" class="btn btn--dark" data-add="kit" aria-label="Add the Discovery Kit to bag">Add to bag</button>
      </div>
    </article>"""


def build_home():
    main = (SRC / "home-main.html").read_text()
    main = main[len('<main id="main">'):-len("</main>")]
    main = main.replace('src="assets/', 'src="{B}assets/').replace('srcset="assets/', 'srcset="{B}assets/') \
               .replace(', assets/', ', {B}assets/').replace('data-src-small="assets/', 'data-src-small="{B}assets/') \
               .replace('<source src="assets/', '<source src="{B}assets/')
    main = main.replace('href="#fragrances">Shop the collection', 'href="{B}shop.html">Shop the collection')
    main = main.replace('href="#house">Explore', 'href="{B}the-house.html">Explore')
    main = main.replace('href="#manifesto">Our vision', 'href="{B}the-house.html">Our vision')
    main = main.replace(
        '<button type="button" class="btn btn--light" data-add="kit">Add the kit to bag' + ARROW + '</button>',
        '<div style="display:flex;flex-wrap:wrap;gap:10px"><button type="button" class="btn btn--light" data-add="kit">Add the kit to bag'
        + ARROW + '</button><a class="btn" style="color:var(--blush)" href="{B}discovery-kit.html">View the kit</a></div>')
    main = main.replace("{SHOP_CARDS}", shop_cards())
    page("index.html", "ODIRAH · Intimately you",
         "ODIRAH is a house of fragrance. The Archetypes: HER, six fragrances for the worlds within you.",
         main, has_hero=True)


NOTES = [("top", "Top notes", "botanical-top"), ("heart", "Heart notes", "botanical-heart"), ("base", "Base notes", "botanical-base")]


def notes_list(cls="notes"):
    return f'<ul class="{cls}">' + "".join(
        f'<li><img src="{{B}}assets/illustrations/{f}.svg" width="120" height="120" loading="lazy" decoding="async" alt=""><div><h3>{t}</h3><p>To be announced with the launch.</p></div></li>'
        for _, t, f in NOTES) + '</ul>'


COLLECTION_INTRO = [
    "Throughout history, the feminine has found expression through recurring figures in mythology, literature and art. Beyond their symbolic forms lie universal qualities that transcend generations and cultures, continuing to resonate within the contemporary woman.",
    "Every woman carries within her a spectrum of feminine energies. The innocence that precedes experience, the tenderness that seeks connection, the intensity of desire, the spirit that longs for distant horizons, the dignity of quiet power and the wisdom that restores what life has altered.",
    "These energies are neither fixed nor mutually exclusive. They coexist, evolve and reveal themselves throughout the passage of life, reflecting the multifaceted nature of femininity.",
    "It is from this understanding that The Archetypes: HER was born. Through the art of perfumery, ODIRAH transmutes the energy of these timeless archetypes into scent.",
    "Six fragrances, each giving sensory form to a distinct dimension of femininity.",
]


def build_collection():
    t = COLLECTION_INTRO
    portals = "".join(f"""<a class="panel portal" href="{{B}}archetypes/{a['id']}.html">
      <span class="portal-img">{img("{B}", a["id"], "Painting for " + a["arch"] + ": " + a["world"], "(max-width:860px) 50vw, 33vw")}</span>
      <span class="portal-txt"><span class="portal-name">{e(a['name'])}</span><span class="label">{a['n']} · {a['arch']}</span></span>
    </a>""" for a in ARCH)
    body = f"""
  <section class="mosaic split rev" aria-labelledby="col-title">
    <div class="panel text-panel prose-panel centred">
      <h1 id="col-title">The Archetypes: HER</h1>
      <p class="prose reveal">{e(t[0])}</p>
    </div>
    <figure class="panel media" style="margin:0">{wide("{B}", "six-mirrors", "A woman in white walks between six mirrors in a red rock desert, a different reflection in each.", lazy=False)}</figure>
  </section>

  <section class="mosaic split" aria-label="Feminine energies">
    <figure class="panel media" style="margin:0">{wide("{B}", "col-mirror", "A woman in cream lace at a dressing table by candlelight, her reflection looking back at her from an old mirror.")}</figure>
    <div class="panel text-panel prose-panel centred">
      <p class="prose reveal">{e(t[1])}</p>
      <p class="prose reveal">{e(t[2])}</p>
    </div>
  </section>

  <section class="mosaic split rev" aria-label="The collection">
    <div class="panel text-panel prose-panel centred">
      <div class="reveal" style="display:grid;gap:18px">
        <p class="prose">{e(t[3])}</p>
        <p class="prose">{e(t[4])}</p>
      </div>
      <div class="reveal">
        <p class="passages">Six passages into the same universe.</p>
        <p class="passages-sub">Six expressions of one infinitely layered existence.</p>
      </div>
    </div>
    <figure class="panel media" style="margin:0">{wide("{B}", "col-passage", "A woman in a long white gown walks alone through a corridor of carved sandstone arches glowing with amber light.")}</figure>
  </section>

  <section class="mosaic portals" aria-label="The six archetypes">{portals}</section>
"""
    body += KIT_SPLIT.replace("{KIT_IMG}", wide("{B}", "kit-fan", "The six Discovery Kit vials laid out in a fan on sand-coloured linen."))
    page("collection.html", "The Archetypes: HER · ODIRAH",
         "Six fragrances, six feminine archetypes: The Maiden, The Lover, The Seductress, The Wanderer, The Queen and The Healer.",
         body, current="collection.html")


def build_archetype(a):
    i = ARCH.index(a)
    nx = ARCH[(i + 1) % len(ARCH)]
    body = f"""
  <section class="mosaic" aria-labelledby="a-title">
    <div class="panel arch-hero">
      {wide("{B}", "arch-" + a["id"], "Editorial photograph for " + a["arch"] + ".", lazy=False)}
      <div class="arch-hero-copy">
        <h1 id="a-title">{a['arch']}</h1>
        <p class="arch-frag">{e(a['name'])}</p>
        <p class="arch-intro">{e(a['story'])}</p>
      </div>
    </div>
  </section>

  <section class="mosaic split even rev" aria-labelledby="a-arch">
    <div class="panel text-panel">
      <h2 id="a-arch" class="sec-h">The Archetype</h2>
      <p class="dense reveal" style="max-width:34rem">{e(a['text'])}</p>
    </div>
    <figure class="panel media" style="margin:0">{img("{B}", "product-" + a["id"], "The " + a["name"] + " bottle styled in its world: " + a["world"], "(max-width:860px) 100vw, 50vw")}</figure>
  </section>

  <section class="mosaic split even painting" aria-labelledby="world-title">
    <figure class="panel media" style="margin:0">{img("{B}", a["id"], "Painting for " + a["arch"] + ": " + a["paint"], "(max-width:860px) 100vw, 50vw", h=1385)}</figure>
    <div class="panel story-panel">
      <h2 id="world-title" class="reveal">Her world</h2>
      <figure class="world-art reveal"><img src="{{B}}assets/illustrations/world-{a['id']}.svg" width="1792" height="2432" loading="lazy" decoding="async" alt="Line drawing of {e(a['name'])}’s world: {e(a.get('draw', a['world']))}"></figure>
      <p class="dense reveal">{e(a['paint'])}</p>
    </div>
  </section>

  <section class="mosaic olf" aria-label="The fragrance">
    <div class="panel olf-panel">
      <h2 class="sec-h">The Olfactory Expression</h2>
      <p class="olf-lede reveal">The feminine energy of {a['arch'].replace('The ', 'the ')}, transmuted into scent.</p>
      <p class="tba reveal">The full fragrance narrative will be published with the launch.</p>
    </div>
    <div class="panel olf-panel">
      <h2 class="sec-h">The Olfactory Composition</h2>
      {notes_list()}
    </div>
  </section>

  <section class="mosaic arch-end" aria-label="Shop and continue">
    <div class="panel arch-buy">
      <figure class="pack-art"><img src="{{B}}assets/img/bottles/{a['id']}.webp" width="478" height="665" loading="lazy" decoding="async" alt="The {e(a['name'])} bottle."></figure>
      <div class="arch-buy-copy">
        <h2>{e(a['name'])}</h2>
        <div class="price-row"><span>Eau de parfum · 100 ml</span><span class="price">Price on launch</span></div>
        <a class="btn btn--dark" href="{{B}}fragrances/{a['id']}.html">Shop the fragrance{ARROW}</a>
      </div>
    </div>
    <a class="panel arch-next" href="{{B}}archetypes/{nx['id']}.html">
      {img("{B}", nx["id"], "", "(max-width:860px) 100vw, 50vw")}
      <span class="arch-next-copy"><span class="arch-next-h">Continue the journey</span><span class="arch-next-to">{nx['n']} · {nx['arch']}, {e(nx['name'])}{ARROW}</span></span>
    </a>
  </section>
"""
    page(f"archetypes/{a['id']}.html", f"{a['arch']} · {a['name']} · ODIRAH",
         f"{a['arch']}: the archetype behind {a['name']}, from The Archetypes: HER by ODIRAH. {a['story']}",
         body, current="collection.html")


def build_fragrance(a):
    def slide(inner, cls=""):
        return f'<figure class="slide{cls}">{inner}</figure>'
    pack = slide(f'<img src="{{B}}assets/img/bottles/{a["id"]}.webp" width="478" height="665" decoding="async" alt="The {e(a["name"])} bottle, its name in gold on the glass.">', " pack-art")
    styled = slide(img("{B}", "product-" + a["id"], "The " + a["name"] + " bottle styled in its world: " + a["world"], "(max-width:960px) 100vw, 66vw"))
    box = slide(img("{B}", "box-" + a["id"], "The " + a["name"] + " box, printed with its painting, beside the bottle on a sandstone slab.", "(max-width:960px) 100vw, 66vw"))
    detail = slide(img("{B}", "detail-" + a["id"], "Detail of the " + a["name"] + " bottle: the round stone stopper and gold collar.", "(max-width:960px) 100vw, 66vw"))
    slides = [pack, styled, box, detail]
    if a["id"] == "stars-and-whisper":
        slides.insert(1, slide(img("{B}", "bottle-on-stone", "The Stars & Whisper bottle resting on a rock in warm light.", "(max-width:960px) 100vw, 66vw")))
    dots = "".join(f'<button type="button" aria-label="Image {k + 1} of {len(slides)}"{" aria-current=\"true\"" if k == 0 else ""}></button>' for k in range(len(slides)))
    body = f"""
  <section class="mosaic pdp" aria-labelledby="p-title">
    <div class="panel carousel" data-carousel aria-roledescription="carousel" aria-label="{e(a['name'])} images">
      <div class="car-in">
      <div class="track" data-track tabindex="0">{''.join(slides)}</div>
      <button type="button" class="car-arrow prev" data-prev aria-label="Previous image"><svg aria-hidden="true"><use href="#arrow"/></svg></button>
      <button type="button" class="car-arrow next" data-next aria-label="Next image"><svg aria-hidden="true"><use href="#arrow"/></svg></button>
      <div class="dots" data-dots>{dots}</div>
      </div>
    </div>
    <div class="panel buy-panel">
      <div>
        <h1 id="p-title"><span class="h-coll">The Archetypes: HER</span><span class="h-name">{e(a['name'])}</span></h1>
        <p class="arch-name label">{a['arch']}</p>
      </div>
      <div class="price-row"><span>Eau de parfum · 100 ml</span><span class="price">Price on launch</span></div>
      <button type="button" class="btn btn--dark" data-add="{a['id']}" data-main-add>Add to bag{ARROW}</button>
      <p class="story">{a['story']}</p>
      <div class="olf-comp">
        <h2>The Olfactory Composition</h2>
        {notes_list("notes compact")}
      </div>
      <div class="acc">
        <details><summary>Product details</summary><p>Product details will be added before launch.</p></details>
        <details><summary>Ingredients</summary><p>The full ingredient list will be published with the launch.</p></details>
        <details><summary>Delivery &amp; returns</summary><p>Delivery options and costs are shown at checkout. Unopened bottles can be returned; the full policy will be published with the launch.</p></details>
      </div>
      <a class="btn btn--line" href="{{B}}archetypes/{a['id']}.html">Discover the archetype{ARROW}</a>
      <a class="kit-link" href="{{B}}discovery-kit.html"><span>Not sure yet? Try all six in the Discovery Kit.</span>{ARROW}</a>
    </div>
  </section>

  <section class="mosaic" aria-labelledby="others-title">
    <div class="panel title-panel" style="min-height:0">
      <h2 id="others-title" style="font-size:clamp(2rem,1.5rem + 1.8vw,3.2rem)">Explore the collection</h2>
      <p>Each archetype is a different part of the same inner world. Compare them, or meet all six in the Discovery Kit.</p>
    </div>
  </section>
  <section class="mosaic shop-list" aria-label="The other five fragrances and the Discovery Kit">{shop_cards(exclude=a['id'])}{KIT_CARD}</section>
"""
    sticky = f"""<div class="sticky-buy" data-sticky-buy aria-hidden="false"><span class="script">{e(a['name'])}</span><button type="button" class="btn btn--dark" data-add="{a['id']}">Add to bag</button></div>"""
    page(f"fragrances/{a['id']}.html", f"{a['name']} · {a['arch']} · ODIRAH",
         f"{a['name']}, {a['arch']}. Eau de parfum, 100 ml, from The Archetypes: HER by ODIRAH. {a['story']}",
         body, current="shop.html", extra_end=sticky)


def build_kit():
    vials = "".join(f"""<article class="panel tile">
      <a class="shot pack" href="{{B}}fragrances/{a['id']}.html" aria-label="{e(a['name'])}"><img src="{{B}}assets/img/bottles/{a['id']}.webp" width="478" height="665" loading="lazy" decoding="async" alt="The {e(a['name'])} bottle."></a>
      <div class="tile-body"><div class="tile-top"><span class="label">{a['n']}</span></div>
      <div class="tile-name"><h3><a href="{{B}}fragrances/{a['id']}.html" style="text-decoration:none">{e(a['name'])}</a></h3><span class="vol">7/10 ml</span></div>
      <p class="arch-name label">{a['arch']}</p>
      <p class="story">{a['story']}</p>
    </div></article>""" for a in ARCH)
    body = f"""
  <section class="mosaic pdp" aria-labelledby="kit-h1">
    <div class="gallery">
      <figure class="panel wide" style="margin:0"><img src="{{B}}assets/img/discovery-kit-1600.webp" srcset="{{B}}assets/img/discovery-kit-800.webp 800w, {{B}}assets/img/discovery-kit-1600.webp 1600w" sizes="(max-width:960px) 100vw, 66vw" width="1600" height="1200" decoding="async" alt="The Discovery Kit: an open brown linen box holding six slim glass vials of amber fragrance with stone caps."></figure>
    </div>
    <div class="panel buy-panel" style="min-height:0">
      <div>
        <h1 id="kit-h1" style="font-family:var(--f-serif);font-weight:500;font-size:clamp(2.8rem,2rem + 2.4vw,4.4rem)">Discovery Kit</h1>
        <p class="arch-name label">The Archetypes: HER</p>
      </div>
      <p class="story">All six archetypes in one box, so you can meet each of them before choosing a full size.</p>
      <ul class="spec" style="border-color:var(--line)">
        <li style="border-color:var(--line)"><span style="color:var(--brown)">Inside</span><span>All six fragrances</span></li>
        <li style="border-color:var(--line)"><span style="color:var(--brown)">Vials</span><span>6 × 7 or 10 ml (to be confirmed)</span></li>
        <li style="border-color:var(--line)"><span style="color:var(--brown)">Box</span><span>Dedicated Discovery Kit box</span></li>
      </ul>
      <div class="price-row"><span>Complete set</span><span class="price">Price on launch</span></div>
      <button type="button" class="btn btn--dark" data-add="kit" data-main-add>Add to bag{ARROW}</button>
    </div>
  </section>

  <section class="mosaic" aria-labelledby="inside-title">
    <div class="panel title-panel" style="min-height:0">
      <h2 id="inside-title" style="font-size:clamp(2rem,1.5rem + 1.8vw,3.2rem)">What’s inside</h2>
      <p>One vial of each archetype. Every vial leads to its full-size fragrance.</p>
    </div>
  </section>
  <section class="mosaic tiles" aria-label="The six vials">{vials}</section>

  <section class="mosaic three" aria-label="How to choose your full size">
    <div class="panel"><span class="label corner">1</span><div><h3>Wear one a day</h3><p>On skin, not paper. Give each archetype a whole day to unfold.</p></div></div>
    <div class="panel"><span class="label corner">2</span><div><h3>Notice which one stays</h3><p>The one you think about in the evening is usually the one.</p></div></div>
    <div class="panel"><span class="label corner">3</span><div><h3>Choose her in 100 ml</h3><p>Every vial in the box leads to its full-size fragrance page.</p></div></div>
  </section>

  <section class="mosaic split rev" aria-labelledby="kit-faq">
    <div class="panel text-panel">
      <h2 id="kit-faq" style="font-size:clamp(2rem,1.5rem + 1.8vw,3.2rem)">Questions about the kit</h2>
      <div class="acc">
        <details><summary>Can I buy a single vial?</summary><p>No. The Discovery Kit is sold as a complete set of all six fragrances.</p></details>
        <details><summary>How large are the vials?</summary><p>Each vial holds 7 or 10 ml. The final size will be confirmed before launch.</p></details>
        <details><summary>Does the kit count towards a full size?</summary><p>To be confirmed by the house before launch.</p></details>
      </div>
    </div>
    <figure class="panel media wide" style="margin:0">{wide("{B}", "stopper", "Close-up of the round stone stopper and gold collar of the full-size ODIRAH bottle.")}</figure>
  </section>
"""
    sticky = f"""<div class="sticky-buy" data-sticky-buy><span class="label">Discovery Kit</span><button type="button" class="btn btn--dark" data-add="kit">Add to bag</button></div>"""
    page("discovery-kit.html", "Discovery Kit · The Archetypes: HER · ODIRAH",
         "All six ODIRAH fragrances in one Discovery Kit, so you can meet each archetype before choosing a full size.",
         body, current="discovery-kit.html", extra_end=sticky)


def build_shop():
    cards = shop_cards(eager=3)
    kit = f"""<article class="panel shop-card shop-kit" data-type="kit">
      <a class="shop-img" href="{{B}}discovery-kit.html" tabindex="-1" aria-hidden="true">{wide("{B}", "kit-hand", "")}</a>
      <div class="shop-body">
        <h2><span class="h-coll">The Archetypes: HER</span><a href="{{B}}discovery-kit.html">Discovery Kit</a></h2>
        <p class="shop-arch">All six archetypes, to meet before you choose a full size.</p>
        <p class="shop-meta"><span>6 × 7 or 10 ml</span><span>Price on launch</span></p>
        <button type="button" class="btn btn--dark" data-add="kit" aria-label="Add the Discovery Kit to bag">Add to bag</button>
      </div>
    </article>"""
    body = """
  <section class="mosaic" aria-labelledby="shop-title">
    <div class="panel title-panel shop-title">
      <h1 id="shop-title">Shop</h1>
      <div class="chips" role="group" aria-label="Filter products">
        <button type="button" class="chip" data-filter="all" aria-pressed="true">All <span>7</span></button>
        <button type="button" class="chip" data-filter="fragrance" aria-pressed="false">Fragrances <span>6</span></button>
        <button type="button" class="chip" data-filter="kit" aria-pressed="false">Discovery Kit <span>1</span></button>
      </div>
    </div>
  </section>
  <section class="mosaic shop-list" aria-label="All products">""" + cards + kit + """</section>
"""
    page("shop.html", "Shop · ODIRAH", "Shop all six fragrances from The Archetypes: HER and the Discovery Kit.",
         body, current="shop.html")


PHILOSOPHY = [
    "ODIRAH was born from a fascination with the invisible architecture of human nature — the intricate interplay of memory, instinct, desire, time and circumstance that shapes the essence of who we are.",
    "Drawing upon psychology and the expressive power of art, ODIRAH explores the complexity of human identity through perfumery, giving sensory form to that which cannot always be articulated.",
    "Each creation is an olfactory expression of an inner world, a composition that transcends the purely aesthetic to evoke emotion, awaken memory and inspire a deeper sense of recognition.",
    "Here, fragrance becomes more than an expression of individuality. It becomes an intimate encounter with the self.",
]
STORY = [
    "ODIRAH traces its origins to our founder’s enduring fascination with the human psyche and the subtle divide between who we are and how we are perceived.",
    "Among the most profound of human desires is the desire to be seen. Beyond the need for recognition lies something far more intimate: the longing to be understood in the depth of our being, to know that our existence has mattered and that we have not passed through life unnoticed.",
    "Yet there is an invisible dimension to every individual, an essence that is not always apparent at first glance. While some possess the sensitivity to perceive it intuitively, others may never look beyond what is immediately visible.",
    "In our desire to be understood, we often find ourselves performing for those who witness our lives. Yet the entirety of who we are cannot always be conveyed through words or appearances.",
    "It was from this reflection that the idea of ODIRAH emerged: the desire to create a medium through which the invisible self could manifest without the necessity of performance.",
    "Perfumery became its language. Invisible by nature yet profoundly perceptible, fragrance possesses the ability to communicate what words may never fully reveal.",
    "ODIRAH was conceived to give presence to the unseen, allowing the essence of an individual to be felt before a single word is spoken.",
]


def build_house():
    lines = ["To the invisible self.",
             "To the many layers of the human experience, shaped by memory, instinct, desire, time and circumstance.",
             "To the worlds we carry within us.",
             "Some are quiet. Some hold fire. Some are softly lit.",
             "Some remain closed until we are ready to enter them again.",
             "We are ever-changing. We do not belong to one narrative.",
             "We move through time without losing the essence of who we are.",
             "Within us lives a strength that can be fierce, unyielding and certain, yet fluid enough to move freely through the world.",
             "Not to perform. Not to play a role. But to feel fully alive.",
             "ODIRAH exists as a house for those worlds.",
             "Each fragrance is not a character to become, but a passage into a world already within you."]
    lines_html = "".join(f'<span class="ink"><span class="ink-t">{e(l)}</span></span>' for l in lines)
    phil = "".join(f'<p>{e(t)}</p>' for t in PHILOSOPHY)
    story = "".join(f'<p>{e(t)}</p>' for t in STORY)
    body = f"""
  <section class="mosaic split" id="philosophy" aria-labelledby="house-title" style="scroll-margin-top:84px">
    <figure class="panel media tall" style="margin:0">{wide("{B}", "mirror-wide", "A woman in white stands before a tall mirror in a red rock desert, her reflection looking back.", lazy=False)}</figure>
    <div class="panel text-panel prose-panel">
      <h1 id="house-title">A House of Inner Architecture</h1>
      <div class="prose-stack reveal">{phil}</div>
    </div>
  </section>

  <section class="mosaic split rev story-split" aria-labelledby="story-title">
    <div class="panel text-panel prose-panel">
      <h2 id="story-title" class="sec-h">Our story</h2>
      <div class="prose-cols reveal">{story}</div>
    </div>
    <figure class="panel media" style="margin:0">{wide("{B}", "campaign-dune", "A woman in a long linen gown walks away across a dune at dusk, a silk scarf trailing in the wind.")}</figure>
  </section>

  <section class="mosaic" id="manifesto" aria-labelledby="man-title" style="scroll-margin-top:84px">
    <div class="panel manifesto-panel">
      <h2 id="man-title" class="reveal">Here’s to the unseen.</h2>
      <p class="lines">{lines_html}<span class="ink last"><span class="ink-t">You are not one version of yourself.</span></span></p>
    </div>
  </section>

  <section class="mosaic split" id="art-of-perfumery" aria-labelledby="art-title" style="scroll-margin-top:84px">
    <figure class="panel media" style="margin:0">{wide("{B}", "atelier", "A perfumer’s desk with small glass vials of amber essences, a pipette, blotters, iris root and vanilla pods in warm window light.")}</figure>
    <div class="panel text-panel prose-panel">
      <h2 id="art-title" class="sec-h">The Art of Perfumery</h2>
      <div class="reveal" style="display:grid;gap:18px">
        <p class="prose">How ODIRAH translates emotions, symbolism and artistic inspiration into fragrance.</p>
        <p class="tba">The full text will be supplied by the house.</p>
      </div>
    </div>
  </section>

  <section class="mosaic split rev" id="commitment" aria-labelledby="com-title" style="scroll-margin-top:84px">
    <div class="panel text-panel prose-panel">
      <h2 id="com-title" class="sec-h">Our Commitment</h2>
      <div class="reveal" style="display:grid;gap:18px">
        <p class="prose">The values, principles and ethics of the house, and its commitment to quality.</p>
        <p class="tba">The full text will be supplied by the house.</p>
      </div>
      <p class="reveal"><a class="btn btn--dark" href="{{B}}collection.html">Discover the collection{ARROW}</a></p>
    </div>
    <figure class="panel media" style="margin:0">{wide("{B}", "botanicals", "Two hands holding rose petals and jasmine above linen scattered with sandalwood, vanilla pods and orris root.")}</figure>
  </section>
"""
    page("the-house.html", "The House · ODIRAH",
         "ODIRAH, a house of inner architecture: our philosophy, our story, our manifesto, the art of perfumery and our commitment.",
         body, current="the-house.html")


def build_contact():
    body = f"""
  <section class="mosaic split rev" aria-labelledby="c-title">
    <div class="panel text-panel">
      <div>
        <h1 id="c-title" style="font-size:clamp(2.8rem,1.8rem + 3.4vw,5rem)">Contact</h1>
        <p style="margin-top:18px;max-width:24rem;color:var(--brown)">For questions about the fragrances, an order or the house, write to us. We reply within two working days.</p>
      </div>
      <div class="copy-line"><span>office@odirah.com</span><button type="button" data-copy="office@odirah.com">Copy</button></div>
    </div>
    <div class="panel text-panel" style="justify-content:flex-start">
      <form class="form" data-contact novalidate>
        <div class="field"><label for="c-name">Name</label><input id="c-name" name="name" autocomplete="name"></div>
        <div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="c-topic">Topic</label><select id="c-topic" name="topic"><option>A fragrance</option><option>An order</option><option>The Discovery Kit</option><option>Press and partnerships</option><option>Something else</option></select></div>
        <div class="field"><label for="c-message">Message</label><textarea id="c-message" name="message" required></textarea></div>
        <div><button type="submit" class="btn btn--dark">Send message{ARROW}</button></div>
        <p class="msg" aria-live="polite" data-contact-msg></p>
      </form>
    </div>
  </section>

  <section class="mosaic three" id="help" aria-label="Help" style="scroll-margin-top:84px">
    <div class="panel"><div><h3>Shipping</h3><p>Delivery options, costs and times are shown at checkout once markets are confirmed.</p></div></div>
    <div class="panel"><div><h3>Returns</h3><p>Unopened bottles can be returned. The full returns policy will be published with the launch.</p></div></div>
    <div class="panel" id="legal" style="scroll-margin-top:84px"><div><h3>Legal</h3><p>Terms of sale, privacy policy and cookie policy will be published with the launch.</p></div></div>
  </section>
"""
    page("contact.html", "Contact · ODIRAH", "Contact the house of ODIRAH, with help on shipping, returns and legal information.",
         body, current=None)


def build_404():
    body = """
  <section class="mosaic" aria-labelledby="nf">
    <div class="panel lost">
      <h1 id="nf">This world is closed for now.</h1>
      <p style="color:var(--brown);max-width:28rem">The page you were looking for does not exist, or has moved. The six archetypes are still here.</p>
      <a class="btn btn--dark" href="{B}collection.html">Meet the archetypes</a>
    </div>
  </section>"""
    page("404.html", "Page not found · ODIRAH", "Page not found.", body)


if __name__ == "__main__":
    build_home()
    build_collection()
    for a in ARCH:
        build_fragrance(a)
        build_archetype(a)
    build_kit()
    build_shop()
    build_house()
    build_contact()
    build_404()
    for p in sorted(SITE.rglob("*.html")):
        print(p.relative_to(ROOT))
