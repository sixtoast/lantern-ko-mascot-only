# Lantern-ko — Character Part Map

**Status:** First-pass inventory, based on visual inspection of the uploaded transparent PNGs and the creator's clarifications.  
**Scope:** Character artwork only. The full-body visual reference is now available; the lantern body and lantern components are still not present as separate rig assets.

**Full-body reference:** [FFD5239D-A706-4290-B3AC-A0350D98BBE2.jpeg](../mascot-assets/FFD5239D-A706-4290-B3AC-A0350D98BBE2.jpeg). See [full-body reference analysis](full-body-reference-analysis.md) for the assembly landmarks and pose caveats, and [reference alignment findings](reference-alignment-findings.md) for provisional leg/boot and arm comparisons.

This is an organisation and rig-planning document, not a claim that every piece is already rig-ready. Preserve the original files unchanged.

## 1. Head and face

| Source file(s) | Identified part | Intended use | Confidence / notes |
|---|---|---|---|
| `IMG_2227.png` | Face/head base with ears and no facial features | Base layer for the face | High |
| `IMG_2233.png` | Dark-plum cat hood, including the small cat-face detail | Hood layer above/around the head | High |
| `IMG_2234.png`, `IMG_2235.png` | Separate cat ears with coral-pink inner-ear details | Ear movement / hood-ear layers | High |
| `IMG_2236.png` | Main front white bob section | Front hair | High |
| `IMG_2237.png`, `IMG_2238.png` | Left and right side hair locks | Side-hair movement | High |
| `IMG_2239.png` | Small squiggly strand/detail from the top of the hair; uploaded sideways to save space | Top-hair accent; rotate to its intended orientation when placing | Confirmed by creator |
| `IMG_2240.png` | Back white bob section | Rear hair, behind head/face | High |
| `IMG_2215.png`, `IMG_2217.png`, `IMG_2220.png` | Small pink facial overlays | Likely blush/face accents; exact assignment needs expression-sheet placement | Tentative |
| `IMG_2229.png`–`IMG_2232.png` | Blush/cheek shading overlays | Reusable cheek/blush states | High |

### Facial feature library

These files form a set of interchangeable facial features and expression parts. They should be kept separate rather than merged into the face base.

- **Eye artwork / eye states:** `IMG_2198.png`, `IMG_2200.png`, `IMG_2201.png`, `IMG_2203.png`, `IMG_2205.png`, `IMG_2216.png`, `IMG_2218.png`, `IMG_2219.png`, `IMG_2221.png`, `IMG_2223.png`, `IMG_2225.png`, `IMG_2226.png`.
- **Mouth artwork / mouth states:** `IMG_2199.png`, `IMG_2202.png`, `IMG_2204.png`, `IMG_2217.png`, `IMG_2220.png`, `IMG_2222.png`, `IMG_2224.png`.
- **Fine eye/eyelid/brow line details:** `IMG_2206.png`–`IMG_2214.png`.

The exact expression pairing (which left/right eye and mouth make each expression) has not yet been confirmed. Build an expression atlas before assigning names such as happy, worried or sleepy. `IMG_2198.jpeg` is a visual reference/preview, not a separate rig part.

## 2. Clothing and accessories

| Source file(s) | Identified part | Intended use | Confidence / notes |
|---|---|---|---|
| `IMG_2242.png` | Inner/back section of the cape, visible behind the dress | Rear cape layer; sits behind `IMG_2250.png` | Confirmed by creator |
| `IMG_2243.png` | Top/outer section of the cape | Cape layer resting above the dress | Confirmed by creator |
| `IMG_2244.png` | Dark-plum ruffled collar / neckpiece | Neck accessory, above dress | High |
| `IMG_2245.png` | Bow with paw-print centre | Bow knot / central bow piece | High |
| `IMG_2246.png` | Left ribbon of the bow | Left bow tail | Confirmed by creator |
| `IMG_2247.png` | Right ribbon of the bow | Right bow tail | Confirmed by creator |
| `IMG_2250.png` | Cream dress torso/body garment with dark-plum sailor collar, buttons, flared skirt and dark hem | Main clothing layer | High |
| `IMG_2246.png`, `IMG_2247.png` | Bow ribbons | Keep independently movable from the bow centre | Confirmed by creator |

**Confirmed cape/dress stacking order:** `IMG_2242.png` is the inner/back of the cape and sits behind `IMG_2250.png` (the dress). `IMG_2243.png` is the top section of the cape and rests above the dress. Preserve these as separate layers so the cape can be animated independently.

## 3. Hands, arms and lantern grip

| Source file(s) | Identified part | Intended use | Confidence / notes |
|---|---|---|---|
| `IMG_2259.png` | Hand gripping the lantern handle | Lantern-holding hand pose | Confirmed by creator |
| `IMG_2260.png`–`IMG_2263.png` | Four alternate hand poses: open/splayed, pointing and fist-like variants | Hand pose swaps; exact left/right assignment still to be checked | High for pose family |
| `IMG_2283.png`, `IMG_2285.png`, `IMG_2287.png`, `IMG_2289.png`, `IMG_2291.png`, `IMG_2293.png` | Pale hand/arm pieces without the visible dark-plum cuff | Arm/hand pose or exposed-hand variants | Tentative; exact joints and left/right assignment need alignment test |
| `IMG_2284.png`, `IMG_2288.png`, `IMG_2292.png`, `IMG_2294.png` | Pale hand/fist pieces with dark-plum cuff and coral scalloped ruffle | Cuffed hand/arm pose variants | Tentative; exact pose assignment needs alignment test |
| `IMG_2286.png`, `IMG_2290.png` | Bent/angled pale hand or forearm with dark-plum cuff and coral ruffle | Bent-arm pose variants | Tentative |

## 4. Legs and footwear

A visual inspection pass identifies six **candidate three-part leg/boot sets**. Each appears to combine a skin-coloured leg section with gold-trimmed dark cuff, a separate dark-plum rear boot section and a decorated boot front/outer piece:

- Candidate A: `IMG_2264.png` + `IMG_2265.png` + `IMG_2266.png` (upright leg; front-facing boot).
- Candidate B: `IMG_2267.png` + `IMG_2270.png` + `IMG_2268.png` (angled leg; side-view boot).
- Candidate C: `IMG_2271.png` + `IMG_2272.png` + `IMG_2273.png` (upright leg; side-view boot).
- Candidate D: `IMG_2274.png` + `IMG_2275.png` + `IMG_2276.png` (upright leg; front-facing boot).
- Candidate E: `IMG_2277.png` + `IMG_2278.png` + `IMG_2279.png` (angled leg; side-view boot).
- Candidate F: `IMG_2280.png` + `IMG_2281.png` + `IMG_2282.png` (upright leg; side-view boot).

These are visual candidate groupings, not confirmed left/right assignments or a confirmed neutral-pose pair. Do not mirror or force-fit pieces. See [`limb-asset-inspection.md`](limb-asset-inspection.md) for the detailed visual notes and arm-asset families.

## 5. Not supplied yet

- Lantern body, glass/light insert and any decorative lantern parts: **not uploaded**.
- The lantern-grip hand (`IMG_2259.png`) is present, so the hand pose can be planned now. The lantern itself can be added later without blocking the rest of the character map.

## 6. Rig-readiness checks before building the rig

1. **Create a reference-aligned assembly preview:** use the supplied full-body JPEG for overall proportions and silhouette, while keeping the asymmetric lantern-holding pose distinct from a neutral rig bind pose. See [full-body reference analysis](full-body-reference-analysis.md) and [reference alignment findings](reference-alignment-findings.md). Candidate neutral boots are provisionally A + D; verify before locking them.
2. **Check occlusion:** confirm which pieces sit in front of and behind the face, neck, torso, arms and legs.
3. **Check joint coverage:** make sure elbows, wrists, knees and ankles do not reveal transparent gaps when rotated.
4. **Check pose compatibility:** identify which hand, arm, leg and boot assets are alternate pose swaps rather than continuous skeletal parts.
5. **Build an expression atlas:** pair eye, eyelid/brow and mouth pieces visually before naming expressions.
6. **Keep source exports untouched:** any rotated, trimmed, renamed or rig-prepared copies should be saved as derived assets, not over the originals.

## 7. Open questions for the next inspection pass

- The full-body appearance reference is now available. It establishes the overall silhouette and which side holds the lantern, but it is an asymmetric presentation pose rather than a neutral bind pose. Exact part alignment and pivots still need a derived composite check.
- The cape/dress relationship is confirmed: `IMG_2242.png` behind the dress (`IMG_2250.png`), with `IMG_2243.png` above the dress. Exact pivot points and hidden overlap still need checking.
- Which arm/hand and leg/boot pieces form the neutral standing pose?
- Which eye and mouth combinations correspond to the intended expressions?

These should be resolved by assembling and comparing the actual transparent images, not by guessing from filenames.
