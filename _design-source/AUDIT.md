# Paw & Parcel — Step 0 design audit

Source: Canva site `2-5d-pet-shop-shopify-theme` (home, page-2 product, page-3 collection).
Codelets and extracted copy are in this folder (`*.codelet.html`, `*.json`, `texts.txt`).

## 1. What the design is
A bright, friendly pet-supplies shop with a "2.5D" feel:
- big rounded panels (24–40px radius)
- a **stacked depth shadow**: a solid offset slab under each card plus a soft blur
- photo cards tilted ±4–5°
- floating colour orbs that bob in the hero
- cards that lift on hover

Type is Fraunces (display) with DM Sans (body). Pill buttons, small uppercase eyebrows.

## 2. Inconsistencies between the three pages, and how I'll resolve them
| Topic | Home | Product | Collection | Theme decision |
|---|---|---|---|---|
| Ink colour | #29231f | #26352e | #26342d | One ink token, **#29231f**; the greens become the "moss" accent |
| Accent | coral #eb6c4d | clay #c86f50 | orange #e96c3d | One coral token, plus a deeper coral for buttons (see §4) |
| Body font | DM Sans | Work Sans | DM Sans | **DM Sans** everywhere |
| Currency | $ | ₹ | $ | Prices always come from Shopify (`money` filter) |
| Free-shipping threshold | $49 | ₹2,500 | $60 | One setting, default **$49**, used by the announcement bar and the cart progress bar |
| Header | logo · 4 links · search/account/cart | adds wishlist | adds wishlist count | One header: menu, search, account, **wishlist count**, cart |
| Footer | 4 columns | newsletter + 2 columns | 4 columns + payment tags | One footer: brand + socials, 2 menus, contact, newsletter row, Shopify payment icons |
| Buttons | pills | 15px rounded rectangles | pills | **Pills** (a setting allows rounded rectangles) |

The product page carries leftover numbering ("09 / The details" … "15 / Stay in the loop"). I'll drop the numbers and keep the words as eyebrows.

## 3. Content that must not be invented
Several Canva figures read as facts about a real store. In the theme they are either driven by real data or merchant-typed and hidden when empty:
- star counts ("★★★★★ 4.9", "(128)", "248 happy reviews", "Based on 248 verified snoozers")
  → rendered from the product rating metafield (`reviews.rating` / `reviews.rating_count`, which review apps write); hidden when there are no reviews
- the product-page review cards and filters (Maya R., Dev K., Aisha N.)
  → a reviews-app slot. The theme never ships fake reviews. Merchant-typed testimonial blocks remain available for the homepage.
- "Loved by 18k+ pets", "98% happy customer rating", "48hr dispatch", "4.9/5"
  → merchant-editable settings with a note to only publish true numbers. The demo copy stays as editable placeholders.
- the collection page's "Recently viewed" cards
  → real recently viewed products (localStorage), hidden when there are none

## 4. Accessibility fixes I'll make
- **White text on coral #eb6c4d is 3.1:1**, which fails WCAG AA. Coral buttons will use a deeper coral fill (**#c4502f**, 4.6:1 with white). The bright coral stays for orbs, badges with ink text, and decoration. A setting can restore the original.
- The focus ring becomes a 3px ink outline (Canva used three different colours).
- Tabs (bundle builder, size guide, fit guide) get proper `tablist` roles and arrow-key support.
- Tap targets ≥ 44px; stars get text alternatives.
- Floating orbs, tilts and hover lifts respect `prefers-reduced-motion`. Nothing is hidden in a start state that only an animation undoes (the lesson from Haven).

## 5. How each Canva feature maps to Shopify
**Homepage, in Canva order**
1. Announcement bar
2. Header
3. Hero: blue panel, orbs, two tilted photo cards, note tag, 2 CTAs
4. "Shop by who they are": 4 coloured category cards (collection pickers)
5. "The new favourites": product grid with badge, wishlist, rating, quick view, quick add, and a "See best sellers →" link
6. **Bundle builder**: dog/cat tabs, each with tickable products, a live total and "Add bundle to cart" (real products; adds the ticked ones via the Cart API)
7. Benefits: 3 coloured cards with icons
8. "Best sellers, big tails": carousel with arrows
9. Subscription: image plus 3 ticked points and a CTA
10. Journal: 3 blog cards (real articles)
11. Testimonials: moss band, slider, merchant-typed quotes
12. Size guide: tabs with an image and text per size
13. Paw-points rewards band: coral, links to a loyalty page/app
14. Newsletter: Shopify customer form

**Product page**
- breadcrumb
- gallery: vertical thumbnails, stage with a tilted backing slab, zoom lightbox, counter, video/3D support
- kicker tag, title, sale badge, rating link, price/compare
- size pills plus colour swatches (real variants; colour from the swatch metafield/name)
- quantity, add to cart, wishlist, **Buy now** (dynamic checkout), shipping note
- 4-icon benefit band
- details accordions (description, plus metafield-driven materials, sizing and care)
- **Subscribe & save**: Shopify selling plans with one-time vs subscribe and a frequency select. Shown only when the product has selling plans (needs a subscriptions app).
- "Make it a ritual" add-on cards (complementary products, toggles, running total, added along with the product)
- reviews (app slot plus rating summary)
- fit guide tabs
- related products carousel
- sticky mobile add-to-cart bar

**Collection page**
- breadcrumb
- peach hero with orbs and two photo cards
- 4 stat tiles
- "Browse by what they love" chips (links to collections, or tag filters)
- toolbar: Filters drawer (Shopify facets: pet type, collection, price range, rating, availability), product count, sort, active-filter chips, clear all
- 4-column grid with Quick add / View; load more
- featured banner, shop by pet (3 tiles), bundle banner, subscription callout, single review quote, recently viewed, newsletter

**Global**
- cart drawer with a free-shipping progress bar, quantity, remove, note, and upsell
- search overlay with predictive search
- quick view modal
- mobile menu drawer
- wishlist page
- toast messages

## 6. Images
The Canva photos are Canva/stock media, which I can't ship inside a theme. Every image is an `image_picker` with a soft tinted placeholder (a pet line-art illustration on the card colour) until the merchant uploads their own.

## 7. Build approach
I'll fork Haven's tested commerce backbone (cart drawer, product form, facets, predictive search, wishlist, quick add, reduced-motion-safe animations) and give it a **new visual layer** for Paw & Parcel: tokens, 2.5D depth system, pills, coloured cards and orbs. I'll remove home-decor-only sections and rename the rest. The output is a new unpublished preview theme on the dev store.

## 8. Extras I'll add (beyond Canva)
- free-shipping progress in the cart
- the pet-type chips double as tag filters
- "Shop the look" style **bundle builder** reusable on any page
- FAQ, video reviews (TikTok style), multicolumn, multirow, image with text and the other extra sections from Haven, restyled
- 404, search, blog, article, account and password pages in the same style
