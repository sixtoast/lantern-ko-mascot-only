# Lantern-ko — Limb Asset Inspection

**Status:** Visual inspection pass; candidate groupings only.  
**Source:** Original transparent PNGs in `mascot-assets/`.  
**Rule:** These notes do not alter or rename source artwork. Do not treat a candidate grouping as a confirmed left/right assignment.

## 1. Leg and boot asset families

The six repeated groups appear to use the same three-part visual construction:

1. A skin-coloured leg section ending in a dark-plum band with gold trim.
2. A separate dark-plum rear boot/leg section.
3. A decorated boot front/outer piece.

| Candidate set | Skin/trim section | Rear boot section | Boot front/outer | Visual observation |
|---|---|---|---|---|
| A | `IMG_2264.png` | `IMG_2265.png` | `IMG_2266.png` | Upright leg section; boot shown front-on |
| B | `IMG_2267.png` | `IMG_2270.png` | `IMG_2268.png` | Angled leg section; boot shown from the side |
| C | `IMG_2271.png` | `IMG_2272.png` | `IMG_2273.png` | Upright leg section; boot shown from the side |
| D | `IMG_2274.png` | `IMG_2275.png` | `IMG_2276.png` | Upright leg section; boot shown front-on |
| E | `IMG_2277.png` | `IMG_2278.png` | `IMG_2279.png` | Angled leg section; boot shown from the side |
| F | `IMG_2280.png` | `IMG_2281.png` | `IMG_2282.png` | Upright leg section; boot shown from the side |

**Confidence:** Medium for the repeated three-part construction and the visual groupings above; low for which set belongs on the character's left or right, which leg is nearer the viewer, and which pair is the neutral standing pose. Those require a positioned composite.

Do not mirror any boot or leg piece to force a match. Preserve the original orientation unless the source artwork or creator confirms a mirrored derivative is intended.

## 2. Arm and sleeve asset families

The arm-related files also appear to be modular pose artwork rather than a single continuous arm skeleton.

| Files | Visual description | Current interpretation |
|---|---|---|
| `IMG_2260.png`–`IMG_2263.png` | Four separate hand poses with dark-plum wrist cuffs: open hand, pointing hand, closed/fist-like hand and another open-hand variation | Hand pose swaps; exact side assignment not established |
| `IMG_2283.png`, `IMG_2285.png`, `IMG_2287.png`, `IMG_2289.png`, `IMG_2291.png`, `IMG_2293.png` | Pale arm/hand-shaped pieces with a dark-plum cuff and no visible coral ruffle | Likely a family of alternate arm/hand poses; exact anatomical role is not confirmed |
| `IMG_2284.png`, `IMG_2288.png`, `IMG_2292.png`, `IMG_2294.png` | Pale puffed sleeve/arm shapes with a dark-plum upper cuff and coral scalloped trim | Likely matching sleeve/arm variants; exact pairings are not confirmed |
| `IMG_2286.png`, `IMG_2290.png` | Bent pale arm shapes with dark-plum cuff and coral scalloped trim | Bent-arm pose variants |

The files should not yet be labelled as upper arm, forearm, wrist or hand segments. Their silhouettes suggest pose-specific cut-outs, but their joint boundaries and overlap coverage need to be tested against the torso.

## 3. Confirmed hand holding the lantern

- `IMG_2259.png` is the creator-confirmed hand gripping the lantern handle.
- It is a distinct prop-holding pose, not interchangeable with the four hand pose swaps above.
- The lantern body and its glass/light components have not been supplied yet, so the grip cannot be fully aligned or validated.

## 4. Next validation pass

1. Assemble the torso and cape using the confirmed order: back cape (`IMG_2242.png`) → dress (`IMG_2250.png`) → top cape (`IMG_2243.png`).
2. Position candidate leg sets under the dress and test whether the trim, boot tops and skirt occlusion line up naturally.
3. Test arm/sleeve candidates against the torso and check shoulder and wrist coverage.
4. Only after visual alignment, record left/right, front/back depth and pivot locations.
5. Keep any assembled previews and rig-ready exports in a derived-assets folder. Never overwrite the source PNGs.
