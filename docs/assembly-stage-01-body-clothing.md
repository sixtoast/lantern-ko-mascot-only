# Lantern-ko — Assembly Stage 01: Body and Clothing

**Target:** `mascot-assets/FFD5239D-A706-4290-B3AC-A0350D98BBE2.jpeg`  
**Branch:** `main`  
**Status:** Layer plan established; pixel placement not yet validated.  
**Non-destructive rule:** all source PNGs and the reference JPEG remain unchanged.

## Assembly strategy

Build the body from back to front. The reference image is the visual target for silhouette and proportions, but the separated artwork must remain independently editable. The reference is an asymmetric presentation pose, not the neutral skeletal bind pose.

## Layer stack

| Order (back → front) | Source | Component | Placement rule | Status |
|---:|---|---|---|---|
| 01 | `IMG_2240.png` | Rear white bob | Behind head/face; visible around the sides and lower head | Identified |
| 02 | `IMG_2242.png` | Inner/back cape | Behind dress; broad cream panel with paw motifs | Creator-confirmed |
| 03 | Leg group A or D rear pieces | Rear boot/leg details | Behind matching skin/trim and boot-front pieces | Candidate only |
| 04 | `IMG_2227.png` | Face base | Centre within hood opening | Identified |
| 05 | `IMG_2250.png` | Dress | Central torso/body garment; over inner cape | Creator-confirmed |
| 06 | Arm/sleeve pieces | Upper limb layers | Place behind torso where the shoulder emerges from the dress | Pairing unresolved |
| 07 | Leg group A/D skin-and-trim pieces | Legs | Emerge below dress hem; pair with matching boot layers | Candidate only |
| 08 | `IMG_2243.png` | Outer/top cape panels | Above dress; two separate side panels | Creator-confirmed |
| 09 | `IMG_2233.png` | Cat hood shell | Frames face and hair; preserve the open face aperture | Identified |
| 10 | `IMG_2234.png`, `IMG_2235.png` | Hood ears | Attach to hood top; retain original asymmetry | Identified |
| 11 | `IMG_2236.png`–`IMG_2239.png` | Front hair, side locks and top curl | Front hair overlaps forehead; rotate curl only in a derived copy | Creator-confirmed curl orientation |
| 12 | `IMG_2244.png` | Ruffled neckpiece | At neck, above dress neckline | Identified |
| 13 | `IMG_2246.png`, `IMG_2247.png` | Bow ribbons | Behind/under central bow knot | Creator-confirmed left/right |
| 14 | `IMG_2245.png` | Bow centre | Above ribbon tails, centred below chin | Identified |
| 15 | `IMG_2259.png` | Lantern-grip hand | Character's right hand (viewer-left); attaches to lantern handle | Creator-confirmed |
| 16 | Lantern source assets | Lantern | Hangs from grip on viewer-left | Not supplied |

This table is an initial compositing order, not a claim that every part has a measured transform. Some arm/leg layers may need to move forward or backward after the first overlay test.

## First body-pose target

For the reference-pose preview:
- Viewer-left arm bends down to the lantern grip.
- Viewer-right arm extends out and slightly down.
- Feet are close together and face mostly forward.
- Cape spreads out to both sides.
- Dress remains the central torso silhouette.

For the neutral rig preview:
- Keep the torso/head/costume proportions.
- Relax both arms away from the torso enough to expose joint locations.
- Keep legs in a comfortable, near-parallel stance.
- Do not force the lantern-grip hand into a neutral open-hand pose; retain it as a pose-specific hand swap.

## Provisional leg choice

Candidate A (`2264 + 2265 + 2266`) and candidate D (`2274 + 2275 + 2276`) are the strongest pair to test first because both have upright leg sections and front-facing decorated boots. This is only a test pairing. Do not assign left/right or commit pivot coordinates until a transparent overlay confirms the contours and scale.

## Required validation before calling this assembled

1. Match the assembled head width and total character height to the reference silhouette.
2. Confirm dress neckline, hem and cape boundaries align without visible gaps.
3. Confirm rear boot pieces are covered by their matching leg and boot-front pieces.
4. Confirm arm sleeve ends overlap the torso at the shoulder and hand/wrist joins.
5. Compare the candidate boot pair side by side; reject any pair that requires arbitrary scaling or mirroring.
6. Record each part's transform (x, y, scale, rotation) in a machine-readable manifest once the overlay is measured.
7. Export the composite only to a derived-assets folder; never flatten or replace the source art.

## Current blocker

The reference and individual source artwork have been visually inspected through GitHub, but a trustworthy pixel-aligned composite has not yet been rendered. Exact transforms cannot be derived from the visual thumbnails alone. The next production operation must render the transparent source PNGs at their native dimensions and overlay them against the reference; until then, all placements above remain structural guidance rather than measured coordinates.
