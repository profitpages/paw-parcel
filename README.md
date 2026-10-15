# Paw & Parcel: Shopify OS 2.0 theme (2.5D pet shop)

Built from the Canva site `2-5d-pet-shop-shopify-theme` (home, product page, collection page).
The design audit with every decision is in `_design-source/AUDIT.md`. The original Canva source and extracted copy are in `_design-source/`.

**Look:**
- bright and friendly, in a "2.5D" style: rounded panels with a solid slab under them plus a soft shadow
- tilted photo cards and floating colour orbs
- pill buttons in sentence case
- Fraunces headings and DM Sans body text
- colours: cream, ink, coral, moss, butter, sky, peach and sage

## 1. Install
1. *Online Store › Themes › Add theme › Upload zip* and choose `paw-parcel-pet-theme.zip`.
2. Create the menus `main-menu` (header) and `footer` (the "Need a paw?" column).
3. Create a page with the template `page.wishlist` (the wishlist page) and pick it in *Theme settings › Wishlist*.
4. Replace the placeholder drawings with your photos (section 6).
5. Fill in the figures that are about your store (section 7).

## 2. Theme settings
- **Logo:** upload a logo, or keep the shop name with the coral ♥ badge. The badge character is editable, or leave it blank to hide it.
- **Colors:** 8 colour schemes, plus the Paw & Parcel palette (bright coral, sky, sage, slab tint), the coral button and the Butter / Peach / Oat tints.
- **Typography:** Fraunces 600 and DM Sans, both from Shopify's font library (self-hosted WOFF2, preloaded).
- **Layout:**
  - page width 1240px
  - card radius 26px, image radius 20px
  - button radius 40 (pill)
- **Motion & texture:**
  - lift on hover
  - shadow strength
  - 2.5D slab depth (*Offset frame depth*, 14px)
  - decorative orbs
  - floating motion
- **Free shipping threshold:** $49. It drives the announcement copy and the progress bar in the cart drawer.

### Colour schemes
| Scheme | Use |
|---|---|
| 1 Cream | Page background (#fffaf0) |
| 2 Oat | Alternate bands (product grids, newsletter) |
| 3 Sky | Home hero, size guide |
| 4 Moss | Bundle builder, testimonials |
| 5 Coral | Paw points band (#c4502f with white text, which passes WCAG AA) |
| 6 Ink | Announcement bar, footer, dark banner |
| 7 Peach | Collection hero, subscription panel and callout |
| 8 Sage | Product benefit band, related products, featured banner, total card |

## 3. Pages and sections (Canva order)

**Home:**
- Pet hero
- Category cards ("Shop by who they are")
- Featured products ("The new favourites")
- **Bundle builder** (dog/cat tabs → tick products → live total → add to cart)
- Benefit cards
- Featured products carousel ("Best sellers, big tails")
- Split panel (subscription)
- Blog posts ("The paw print")
- Pet testimonials (slider)
- Size & fit guide
- Callout band (Paw points)
- Newsletter

**Product:**
- Main product:
  - breadcrumb
  - gallery on a tilted slab, with zoom, video/3D and thumbnails
  - type tag, title, rating, price and sale badge
  - description
  - size and colour pickers, with a size guide
  - **Subscribe & save** (block)
  - quantity, add to cart, wishlist, Buy now
  - shipping note
  - sticky mobile bar
- Benefit band
- Product details accordions
- Complete the look ("Make it a ritual" add-ons with a running total)
- Reviews (app slot)
- Size & fit guide ("The right fit for every kind of curl")
- Product recommendations carousel
- Recently viewed

**Collection:**
- Pet hero (collection mode: title, description and image from the collection)
- Stat tiles
- Chip links
- Product grid:
  - filter drawer (Shopify filters)
  - sort, density, active chips
  - load more
- Split panel (feature)
- Category cards ("Shop by pet")
- Split panel (dark bundle banner)
- Callout band (subscription)
- Pet testimonials (single review spotlight)
- Recently viewed
- Newsletter

### Paw & Parcel sections
| Section | What it does |
|---|---|
| **Pet hero** | Colour panel with orbs, two photo cards (tilted, or arch + framed) and a note tag. "Current collection" mode for collection pages. |
| **Category cards** | Tinted cards (photo + body) or tall photos with a pill label. Each card has its own tint. |
| **Bundle builder** | Pet tabs, each with up to 6 products (or a collection). Shoppers tick items, see the live total and add them all in one cart request. Until products are picked, store products fill in (this can be switched off). |
| **Benefit cards** | Three tinted icon cards, or a centred icon band (product page). |
| **Split panel** | Photo beside a colour panel with ✓ points. Presets for subscription, feature and dark banner. |
| **Size & fit guide** | Pill tabs per size: side layout (photo card) or stacked (measurement + tip box). Arrow keys work. The anchor `#size-guide` / `#fit-guide` lets links jump to it. |
| **Pet testimonials** | Moss slider with arrows and a counter, or a single quote with a photo. |
| **Callout band** | Short band with copy and a button (Paw points, subscriptions). |
| **Stat tiles** | Up to 4 small figure tiles. |
| **Chip links** | Pill row. "Tag in this collection" filters the current collection by tag; "Collection link" goes elsewhere. The current chip is highlighted. |

### Extra pet sections
| Section | What it does |
|---|---|
| **Portion calculator** | Pet type, weight (kg/lb) and life stage give daily kcal, grams, grams per meal and optional cups. It uses the standard resting-energy formula (70 × kg^0.75 × life-stage factor) and the food's kcal per 100 g. On product pages the energy comes from `custom.kcal_per_100g`. Hidden without an energy value. Always shown with a "check the pack and your vet" note. |
| **Shop by need** | Round tinted icon tiles (calm, dental, skin & coat, joints, digestion, puppy) linking to collections. Swipes on phones. |
| **Pet club signup** | Newsletter form with pet name, pet type and birthday month. Saved as customer tags: `pet-club`, `pet:dog` / `pet:cat` / `pet:small-pet`, `pet-name:…`, `birthday:may`. Use them to segment birthday emails. |
| **Nutrition panel** (product page) | Ingredient pills, a guaranteed-analysis table and a feeding table, all from product metafields. Hidden on products without them. |
| **Savings calculator** | Spend slider + delivery rhythm give the saving per parcel and per year at your Subscribe & save discount. |
| **Meet the pack** | Customers' pets on tilted polaroid cards with name, breed and "Loves …" product links. |
| **Discount ticket** | Coupon-style band with your code and a Copy button. Hidden until a code is entered. |

Every Haven extra section is included and restyled with pet copy:
- TikTok-style video reviews
- multirow, multicolumn, image with text (floating card)
- collection mosaic, comparison table, FAQ, timeline, gift guide, countdown
- shop the look, slideshow, logos, marquee, and more

To preview them all, add `?view=sections-demo`, `-2` or `-3` to the preview URL. These QA templates are not shipped in the zip.

## 4. Metafields (optional)
*Settings › Custom data › Products.* Empty fields are hidden. Nothing is invented.

| Name | Key | Type | Used by |
|---|---|---|---|
| Care instructions | `custom.care` | Multi-line text | "Care instructions" accordion |
| Materials | `custom.material` | Single line text | "Materials & filling" accordion |
| Shipping note | `custom.shipping_note` | Single line text | "Delivery & returns" accordion |
| Complete the look | `custom.complete_the_look` | List of products | "Make it a ritual" add-ons (overrides the section's picks) |
| Category label | `custom.collection_label` | Single line text | Tag above the product title |
| Badge | `custom.badge` | Single line text | Card badge (a `badge:Text` tag also works; tag `new` for the New badge) |
| Energy | `custom.kcal_per_100g` | Number (decimal) | Portion calculator, Nutrition panel |
| Ingredients | `custom.ingredients` | Multi-line text (comma-separated) | Nutrition panel |
| Guaranteed analysis | `custom.guaranteed_analysis` | Multi-line text, one `Label: value` per line | Nutrition panel |
| Feeding guide | `custom.feeding_guide` | Multi-line text, one `Weight: amount` per line | Nutrition panel |
| Lead time | `custom.lead_time_min`, `custom.lead_time_max` | Integer | Delivery estimate block |

**Pet type filters:** in *Search & Discovery › Filters*, add a filter for product tags (`dog`, `cat`, `small-pet`, …) or a `custom.pet_type` metafield. The Chip links section uses the same tags.

## 5. Apps
- **Subscriptions:** install Shopify Subscriptions (or another selling-plan app) and give products a plan. The product page **Subscribe & save** block then shows one-time vs subscribe, the frequency select and the live price.
  - It is hidden on products without plans.
  - Set the block's badge to your real discount.
- **Reviews:** Judge.me, Okendo or Shopify Product Reviews.
  - Stars come from the standard `reviews.rating` metafields; add the app block inside **Reviews**.
  - Without an app, ratings stay hidden.
- **Loyalty (Paw points):** point the Callout band button at your loyalty app's page. The copy ("1 point per $1") must match your programme.
- **Wishlist:** built in (localStorage), with a header counter, hearts on cards and the product page, and a wishlist page.

## 6. Placeholder drawings to replace
These all show friendly line drawings until you upload photos:
- **Pet hero:** two photos (home and collection)
- **Category cards:** 4 + 3
- **Bundle builder:** one photo per tab
- **Split panels:** one each
- **Size guide:** one per tab
- **Pet testimonials:** customer photos
- **Blog posts:** article images

## 7. Content you must check before launch (not invented by the theme)
- **Testimonials:** the quotes are the designer's Canva copy and the names are placeholders. Replace them with words real customers wrote.
- **Stat tiles:** "98% / 48hr / 4.9/5 / Free over $49". Publish only figures that are true.
- **Collection hero note:** "Loved by happy pets 🐾" (Canva said "18k+"; add a number only if it's real).
- **Dark bundle banner:** "15% off your parcel". Only keep this if a discount really applies.
- **Callout bands:** "1 point per $1", "save 10%". These must match your loyalty and subscription apps.
- **Portion calculator demo:** it uses 380 kcal / 100 g for "Harvest Bowl Food". Enter your food's real value, or rely on the product metafield.
- **Pet club perks:** "A birthday surprise every year" is a promise. Keep it only if you send one.
- **Savings calculator:** the discount (10%) must match your subscription plans.
- **Discount ticket:** create the code in *Shopify › Discounts* before entering it.
- **Shipping and returns copy:** free shipping over $49, dispatch in 1–2 business days, 30-day returns.

## 8. Accessibility & motion
- Coral buttons use #c4502f, which passes 4.5:1 with white text. Bright coral #eb6c4d is used only for decoration.
- Focus ring: 3px ink.
- Tabs use `tablist` roles with arrow keys. Tap targets are ≥ 44px. Stars have text alternatives.
- **Reduced motion:** orbs, tilts, lifts, reveals and slider transitions only animate with `prefers-reduced-motion: no-preference` and *Theme settings › Animations* on. Nothing relies on an animation to become visible.

## 9. QA (development store, preview theme #188875964499)
- **Desktop:** home, product and collection checked against Canva.
- **Bundle builder:** tab switch, totals, and adding 2 items in one request (the cart drawer opened).
- **Other interactions:**
  - testimonial slider and counter
  - guide tabs
  - filter drawer
- **Mobile layout check at 375 and 320px:** no horizontal overflow and no text under 11px on home, product, collection, cart, search and the three demo pages.
- **Theme Check:** 0 errors. One inherited warning remains (a remote review image in the review card snippet).
- Not testable on the dev store:
  - Subscribe & save (no selling plans on the dev store)
  - review stars (no review app)
  - product recommendations (Shopify had no recommendation data yet, so the section hid itself)

## 10. Changes from Canva (for the designer to review)
- **Unified the three pages:** the ink colour, coral accent, DM Sans body font, pill buttons, one header (with a wishlist count) and one footer.
- **Prices:** always from Shopify. Canva mixed $ and ₹.
- **Product page:** removed the "09 / … 15 /" numbering, kept the words as eyebrows. The buy box sits on a white card. Buy now is coral.
- **Collection:**
  - the chips filter by tag
  - the filter drawer uses Shopify's own filters
  - the load more button works with real pagination
  - the sticky add-to-cart bar on mobile is new
- **Section anchors:** the home "Build a bundle" button jumps to the bundle builder (`#bundles`).

## Profit Pages add-ons
Quantity breaks, bundle, reviews and cart upsells come from the store-builder kit (`scripts/theme-addons`). After regenerating templates with `gen_templates.py`, re-run `node store-builder/scripts/theme-addons/apply.cjs <this folder> <key>` so `templates/product.json` gets its quantity-breaks and bundle blocks back.

## Keeping in step with the store builder

The store builder's copy (`store-builder/themes/paw-parcel/src`) is the live version. It has these, applied there:
- the hardening passes
- the theme editor in nine languages (`t:` keys, `locales/*.schema.json`)
- the add-ons kits in `scripts/theme-addons`, including the product-information blocks: Emoji benefits, Urgency text, Clickable discount, Shipping checkpoints and Quantity selector

This repo was synced from that copy on 2026-10-15.

After changing files here:
1. Commit, then import the theme: `node scripts/import-theme.mjs paw-parcel ../paw-parcel-pet-theme`
2. Key and translate any new editor labels:
   - `node scripts/theme-schema-i18n.mjs paw-parcel`
   - `railway run node scripts/i18n-translate.mjs schema`
3. Copy `themes/paw-parcel/src` back here, so the two stay identical.

Never import an older checkout of this repo: it would undo the fixes made in the app.
