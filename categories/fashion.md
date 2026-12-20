# Category Pack C08 — Fashion

- **File:** `categories/fashion.md` | **Status:** `LIVE`
- **Scope:** Broad umbrella for ALL fashion and apparel visuals (runway shows, lookbooks, streetwear drops, couture, pop-up shops, trunk shows, textile showcases). Deep personalization happens below + inside `poster.md.txt`.

## 1. Trigger Keywords & Disambiguation
- **Exact phrases (+4):** `fashion week`, `runway show`, `streetwear drop`, `capsule collection`, `trunk show`, `pop-up store`, `spring summer`, `autumn winter`
- **Core keywords (+2):** `fashion`, `style`, `apparel`, `clothing`, `runway`, `streetwear`, `lookbook`, `outfit`, `textile`, `couture`, `garment`, `collection`, `atelier`, `tailoring`
- **Aliases (+1):** `editorial`, `silhouette`, `fabric`, `stitch`, `drop`, `season`, `archive`, `boutique`, `menswear`, `womenswear`
- **Anti-triggers (-3):** If `skincare`, `makeup`, `salon`, `spa`, `cosmetics` dominate -> defer to `C25` (`beauty.md`). If `discount`, `clearance`, `promo`, `sale` dominate -> defer to `C15` (`marketing.md`).

## 2. Sub-Genre Personalization Matrix *(pick ONE matching the prompt/image; override if user specifies)*
- **High-Fashion / Atelier / Couture:** `PIPE-B` editorial portrait or fabric close-up, `VS-04` wide gallery margins, `TYPE-2` high-contrast serif + tiny tracked sans, `CHR-01`/`CHR-04`/`CHR-09`.
- **Streetwear / Capsule Drop:** `VS-02`/`VS-05`, hard flash or candid daylight crop (`MED-B1`/`MED-A2`), upright grotesque display, `CHR-02`/`CHR-06`/`CHR-09`/`CHR-12`.
- **Runway Show / Presentation:** `COMP-1`/`COMP-7` strong vertical figure crop with calm opposite copy field, `TYPE-1`/`TYPE-2`, `CHR-01`/`CHR-06`/`CHR-09`.
- **Textile / Craft / Sustainable Apparel:** `VS-08`/`VS-07`, tactile weave/linen macro (`META-B1`), `CHR-01`/`CHR-04`/`CHR-07`.

## 3. Existing-Image Anchor Priors (Stage 9 Pass 2 Helper)
- **Identity anchors:** model face/pose/expression, garment silhouette, exact fabric color/pattern/drape, stitching/logo patch, brand wordmark.
- **Factual anchors:** collection/drop title, release date/time, venue/city, edition/season label (only verified).
- **Usually flexible:** messy floor clutter, uneven backdrop crease, stray light stands, calm edge space suitable for crisp type.

## 4. Missed-Element Checklist *(ask or omit — never fabricate)*
- Collection/season/show title + brand attribution.
- Date/time + venue or verified release window (never invent prices, `"Sold Out"`, or URLs!).
- Dress code or invitation status (`By Invitation` / `RSVP` — omit if unprovided).

## 5. Anti-Cliché & Craft Guardrails
- Keep fabric textures believable (drape, weave, seams, creases, natural skin tone); never over-smooth skin into plastic or distort garment color/construction.
- Resist heavy borders, floating starbursts, and loud overlay boxes that fight the garment silhouette—let negative space carry luxury and attitude.

## 6. Fast-Path Micro-Directives
- **Fresh request:** Hero garment form, gesture, or textile macro inside an asymmetric frame; keep type sparse, upright, and razor-sharp.
- **Existing-image update:** Strictly preserve model likeness, exact garment color, cut, and brand mark; elevate framing, tonal balance, and editorial copy restraint.
