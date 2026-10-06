"""Builds Paw & Parcel's JSON templates + header/footer groups from section presets (Canva copy).
Run from anywhere:  python _design-source/tools/gen_templates.py
Writes QA demo pages (templates/index.sections-demo*.json) that list every optional section; they are git-ignored."""
import json, os, re, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def schema(name):
    t = open(f'sections/{name}.liquid', encoding='utf-8').read()
    return json.loads(t[t.index('{% schema %}') + 12:t.index('{% endschema %}')])


def sec(name, preset=None, settings=None, blocks=None):
    sc = schema(name)
    pr = None
    if sc.get('presets'):
        pr = next((p for p in sc['presets'] if p['name'] == preset), None) if preset else sc['presets'][0]
        assert pr is not None or preset is None, (name, preset, [p['name'] for p in sc['presets']])
    st = dict(pr.get('settings', {})) if pr else {}
    st.update(settings or {})
    st = {k: v for k, v in st.items() if v is not None}
    valid = {x['id'] for x in sc.get('settings', []) if 'id' in x}
    bad = set(st) - valid
    assert not bad, (name, bad)
    out = {"type": name, "settings": st}
    bl = blocks if blocks is not None else (pr.get('blocks', []) if pr else [])
    if bl:
        btypes = {b['type']: {x['id'] for x in b.get('settings', []) if 'id' in x} for b in sc.get('blocks', [])}
        out['blocks'] = {}; out['block_order'] = []
        for i, b in enumerate(bl, 1):
            assert b['type'] in btypes, (name, b['type'])
            bad = set(b.get('settings', {})) - btypes[b['type']]
            assert not bad, (name, b['type'], bad)
            bid = f"{b['type'].replace('@', '')}_{i}"
            out['blocks'][bid] = {"type": b['type'], "settings": b.get('settings', {})}
            out['block_order'].append(bid)
    return out


def write(path, secs, layout=None):
    assert len(secs) <= 25, path
    d = {"sections": {k: v for k, v in secs}, "order": [k for k, _ in secs]}
    if layout: d = {"layout": layout, **d}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(d, open(path, 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)


for f in glob.glob('templates/*.json') + glob.glob('templates/customers/*.json'):
    os.remove(f)

BEST = '/collections/all?sort_by=best-selling'

# ---------- HOME (Canva order) ----------
write('templates/index.json', [
    ("hero", sec('pet-hero', settings={"button2_link": "#bundles"})),
    ("categories", sec('category-cards')),
    ("favourites", sec('featured-products', settings={"kicker": "Top picks", "heading": "The new favourites.", "heading_align": "left", "text": "",
        "link_label": "See best sellers →", "link": BEST, "link_position": "header", "limit": 4, "columns": 4, "layout": "grid",
        "card_style": "boxed", "image_ratio": "wide", "card_button": "solid", "quick_add_position": "below", "show_rating": True, "color_scheme": "scheme-2"})),
    ("bundle", sec('bundle-builder')),
    ("benefits", sec('benefit-cards')),
    ("best_sellers", sec('featured-products', 'Bestseller carousel', settings={"kicker": "Loved lately", "heading": "Best sellers, big tails.", "heading_align": "left", "text": "",
        "link_label": "", "layout": "carousel", "limit": 8, "columns": 4, "card_style": "boxed", "image_ratio": "wide", "card_button": "solid", "color_scheme": "scheme-2"})),
    ("subscribe", sec('split-panel', 'Split panel — subscription')),
    ("journal", sec('blog-posts', settings={"kicker": "The paw print", "heading": "Fresh reads for pet people.", "text": "", "link_label": "Read the journal", "limit": 3, "color_scheme": "scheme-1"})),
    ("testimonials", sec('pet-testimonials')),
    ("size_guide", sec('guide-tabs')),
    ("rewards", sec('callout-band')),
    ("newsletter", sec('newsletter', settings={"layout": "center", "field_style": "box", "kicker": "Stay close", "heading": "A little good news for your inbox.",
        "text": "<p>New drops, care notes, and the occasional excellent pet photo. No fluff, unless it is on a dog.</p>",
        "placeholder": "Your email address", "button_label": "Join the pack", "color_scheme": "scheme-2"})),
])

# ---------- PRODUCT ----------
main_blocks = [
    {"type": "kicker", "settings": {"source": "type"}},
    {"type": "title"},
    {"type": "rating"},
    {"type": "price", "settings": {"show_stock": False}},
    {"type": "description", "settings": {"words": 40}},
    {"type": "variant_picker", "settings": {"label_prefix": "Choose a", "size_guide_option": "Size", "size_guide_label": "Size guide", "size_guide_title": "Size guide",
        "size_guide_text": "<p>Measure your pet from nose to tail while they are curled up resting, then allow a little extra room. The fit guide further down this page has a size-by-size breakdown.</p>"}},
    {"type": "subscription"},
    {"type": "buy_buttons", "settings": {"inline_qty": True, "show_buy_now": True, "show_wishlist": True}},
    {"type": "shipping_note", "settings": {"icon": "truck", "text": "Packed with care · Dispatches in 1–2 business days · Free returns within 30 days"}},
]
write('templates/product.json', [
    ("main", sec('main-product', settings={"show_breadcrumb": True, "sticky_bar": True, "thumbs_position": "left", "lifestyle_first": False, "show_badge": True, "show_wishlist": False}, blocks=main_blocks)),
    ("benefits", sec('benefit-cards', 'Benefit band')),
    ("details", sec('product-details', settings={"kicker": "The details", "heading": "Everything your little lounger needs to know", "color_scheme": "scheme-1"}, blocks=[
        {"type": "row", "settings": {"heading": "Why they love it", "source": "description", "open": True}},
        {"type": "row", "settings": {"heading": "Materials & filling", "source": "materials", "content": "<p>Recycled plush fibre, non-slip base, and a supportive high-loft centre cushion.</p>"}},
        {"type": "row", "settings": {"heading": "Sizing & fit", "source": "custom", "content": "<p>Choose a size based on your pet's relaxed, curled-up sleeping length. See the fit guide below.</p>"}},
        {"type": "row", "settings": {"heading": "Care instructions", "source": "care", "content": "<p>Machine wash cover cold on a gentle cycle. Tumble dry low. Fluff the centre insert between washes.</p>"}},
        {"type": "row", "settings": {"heading": "Delivery & returns", "source": "shipping", "content": "<p>Dispatched in 1–2 business days. Free returns within 30 days.</p>"}}])),
    ("nutrition", sec('nutrition-panel')),
    ("portions", sec('portion-calculator', settings={"kcal_per_100g": None, "food_name": "", "button_label": ""})),
    ("ritual", sec('complete-the-look', settings={"kicker": "Make it a ritual", "heading": "Build the ultimate wind-down bundle", "text": "", "link_label": "",
        "limit": 3, "columns": 3, "image_ratio": "wide", "show_bundle": True, "include_current": True, "button_label": "Add the bundle to cart", "color_scheme": "scheme-1"})),
    ("reviews", sec('reviews', settings={"kicker": "Community notes", "heading": "Loved by the nap club", "color_scheme": "scheme-2"})),
    ("fit_guide", sec('guide-tabs', 'Fit guide — product')),
    ("related", sec('product-recommendations', settings={"intent": "related", "kicker": "More tail wags", "heading": "Small joys, big wag potential", "limit": 8, "columns": 4,
        "layout": "carousel", "card_style": "boxed", "image_ratio": "wide", "card_button": "solid", "show_quick_add": True, "color_scheme": "scheme-8"})),
    ("recent", sec('recently-viewed', settings={"kicker": "", "heading": "Recently viewed", "link_label": "", "color_scheme": "scheme-1"})),
])

# ---------- COLLECTION ----------
write('templates/collection.json', [
    ("hero", sec('pet-hero', 'Pet hero — collection')),
    ("stats", sec('stat-tiles')),
    ("chips", sec('chip-links')),
    ("grid", sec('main-collection', settings={"filter_layout": "drawer", "columns": 4, "columns_mobile": "2", "card_style": "boxed", "image_ratio": "wide",
        "quick_add_position": "below", "per_page": 12, "load_more": True}, blocks=[])),
    ("featured", sec('split-panel', 'Split panel — feature')),
    ("shop_by_pet", sec('category-cards', 'Shop by pet')),
    ("bundle_banner", sec('split-panel', 'Split panel — dark banner', settings={"button_link": "/#bundles"})),
    ("subscription", sec('callout-band', 'Callout band — subscription')),
    ("review", sec('pet-testimonials', 'Review spotlight')),
    ("recent", sec('recently-viewed', settings={"kicker": "", "heading": "Recently viewed", "link_label": "", "color_scheme": "scheme-1"})),
    ("newsletter", sec('newsletter', settings={"layout": "split", "field_style": "box", "kicker": "A little note from us", "heading": "Join the good pet people.",
        "text": "<p>New drops, thoughtful tips, and treats worth wagging about.</p>", "placeholder": "Your email address", "button_label": "Join us", "color_scheme": "scheme-8"})),
])

# ---------- Other pages ----------
write('templates/list-collections.json', [("main", sec('main-list-collections', settings={"kicker": "Shop Paw & Parcel", "heading": "All collections", "tile_link_label": "Explore →"}))])
write('templates/cart.json', [("main", sec('main-cart')),
    ("also", sec('featured-products', settings={"kicker": "", "heading": "Little extras they'll love", "heading_align": "left", "link_label": "", "limit": 4, "columns": 4,
        "card_style": "boxed", "image_ratio": "wide", "card_button": "solid", "color_scheme": "scheme-2"}))])
write('templates/search.json', [("main", sec('main-search'))])
write('templates/page.json', [("main", sec('main-page'))])
write('templates/page.contact.json', [("main", sec('main-page')), ("form", sec('contact-form'))])
write('templates/page.wishlist.json', [("main", sec('main-wishlist'))])
write('templates/blog.json', [("main", sec('main-blog'))])
write('templates/article.json', [("main", sec('main-article')),
    ("journal", sec('blog-posts', settings={"heading": "More from the paw print", "kicker": "Keep reading", "link_label": "", "text": ""}))])
write('templates/404.json', [("main", sec('main-404')),
    ("best", sec('featured-products', settings={"kicker": "While you're here", "heading": "Best sellers", "heading_align": "left", "link_label": "", "card_style": "boxed",
        "image_ratio": "wide", "card_button": "solid", "limit": 4, "columns": 4, "color_scheme": "scheme-2"}))])
write('templates/password.json', [("main", sec('main-password'))], layout='password')
for n, s in [("login", "main-login"), ("register", "main-register"), ("account", "main-account"), ("order", "main-order"),
             ("addresses", "main-addresses"), ("activate_account", "main-reset-password"), ("reset_password", "main-reset-password")]:
    write(f'templates/customers/{n}.json', [("main", sec(s))])

# ---------- QA demo pages (git-ignored, never shipped) ----------
optional = [s for s in sorted(os.path.basename(f)[:-7] for f in glob.glob('sections/*.liquid'))
            if not s.startswith('main-') and s not in ('header', 'footer', 'announcement-bar', 'cart-drawer', 'cart-icon-bubble',
               'predictive-search', 'quick-add', 'card-render', 'cart-recommendations')]
entries = []
for n in optional:
    sc = schema(n)
    if not sc.get('presets'): continue
    if 'templates' in sc.get('enabled_on', {}) and 'index' not in sc['enabled_on']['templates']: continue
    for p in sc['presets']:
        key = re.sub(r'[^a-z0-9]+', '_', (n + '_' + p['name']).lower())[:40]
        demo = {'code-ticket': {'code': 'DEMO-CODE'}}.get(n)
        entries.append((key, sec(n, p['name'], settings=demo)))
for i in range(0, len(entries), 25):
    write(f'templates/index.sections-demo{"" if i == 0 else "-" + str(i // 25 + 1)}.json', entries[i:i + 25])
print('demo sections:', len(entries))

# ---------- Header & footer groups ----------
hg = {"type": "header", "name": "Header group", "sections": {
    "announcement": {"type": "announcement-bar", "blocks": {
        "a1": {"type": "announcement", "settings": {"text": "Free standard shipping on orders over $49", "link": "", "icon": "none"}},
        "a2": {"type": "announcement", "settings": {"text": "Easy 30-day returns on every parcel", "link": "", "icon": "none"}}},
        "block_order": ["a1", "a2"], "settings": {"enable": True, "color_scheme": "scheme-6", "caps": False, "interval": 5}},
    "header": {"type": "header", "settings": {"menu": "main-menu", "logo_position": "left", "nav_style": "plain", "sticky": True, "mega_images": True, "cart_style": "icon",
        "show_search": True, "show_account": True, "show_wishlist": True, "color_scheme": "scheme-1", "menu_scheme": "scheme-1",
        "sheet_note": "Free standard shipping on orders over $49."}}},
    "order": ["announcement", "header"]}
json.dump(hg, open('sections/header-group.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
fg = {"type": "footer", "name": "Footer group", "sections": {"footer": {"type": "footer", "blocks": {
    "shop": {"type": "menu", "settings": {"heading": "Shop", "menu": "main-menu"}},
    "help": {"type": "menu", "settings": {"heading": "Need a paw?", "menu": "footer"}},
    "hello": {"type": "text", "settings": {"heading": "Say hello", "text": "<p>Monday–Friday, 9am–5pm. We are always happy to talk pets.</p>"}}},
    "block_order": ["shop", "help", "hello"],
    "settings": {"color_scheme": "scheme-6", "blurb": "<p>A brighter kind of pet supply shop, made for the whole household.</p>", "show_social": True,
                 "show_country": True, "show_language": True, "show_policies": True, "show_payment": True, "copyright": "Made for good pets."}}}, "order": ["footer"]}
json.dump(fg, open('sections/footer-group.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print(sorted(os.listdir('templates')))
